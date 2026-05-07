#!/usr/bin/env python3
"""
Static site builder for data-science-curriculum.org.

Reads:
  - _build/nav.json           : site nav / metadata
  - _build/content/*.md       : lesson content (with YAML-style front-matter)

Writes (next to repo root):
  - index.html
  - <slug>/index.html         : one folder per lesson (preserves URLs)
  - 404.html
  - assets/js/search-index.json
  - sitemap.xml

Run: `python3 _build/build.py`
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import markdown
from markdown.extensions.toc import TocExtension

ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT / "_build"
CONTENT_DIR = BUILD_DIR / "content"
NAV_FILE = BUILD_DIR / "nav.json"


# ---------- Front-matter parsing ----------

FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)

def parse_front_matter(text: str):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    raw = m.group(1)
    body = text[m.end():]
    meta = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    if "order" in meta:
        try:
            meta["order"] = int(meta["order"])
        except ValueError:
            pass
    return meta, body


# ---------- Markdown extensions ----------

CALLOUT_BLOCK_RE = re.compile(
    r"^!!!\s+(?P<kind>[a-zA-Z]+)(?:\s+\"(?P<title>[^\"]*)\")?\s*\n"
    r"(?P<body>(?:    .*\n?)+)",
    re.MULTILINE,
)
CALLOUT_KIND_LABEL = {
    "note": "Note",
    "warning": "Warning",
    "warn": "Warning",
    "success": "Tip",
    "error": "Common mistake",
    "info": "Info",
}
CALLOUT_KIND_CLASS = {
    "note": "",
    "info": "",
    "warning": " callout--warn",
    "warn": " callout--warn",
    "success": " callout--success",
    "error": " callout--error",
}
CALLOUT_KIND_ICON = {
    "default": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>',
    "warning": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>',
    "success": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    "error": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>',
}


def replace_callouts(text: str) -> tuple[str, dict]:
    """Replace callout blocks with stable post-render markers.

    Returns (text_with_markers, marker_to_html_dict).
    Markers are unique HTML comments; we substitute them back AFTER markdown
    rendering, which avoids interactions with the parser's html stash.
    """
    markers: dict[str, str] = {}

    def render_body(md_body: str) -> str:
        return markdown.markdown(md_body, extensions=["fenced_code", "tables"])

    def repl(m):
        kind = m.group("kind").lower()
        title = m.group("title") or CALLOUT_KIND_LABEL.get(kind, kind.title())
        raw_body = m.group("body")
        body_lines = [ln[4:] if ln.startswith("    ") else ln for ln in raw_body.splitlines()]
        body_md = "\n".join(body_lines).strip()
        body_html = render_body(body_md)
        klass = "callout" + CALLOUT_KIND_CLASS.get(kind, "")
        icon_key = (
            "warning" if kind in ("warning", "warn")
            else "success" if kind == "success"
            else "error" if kind == "error"
            else "default"
        )
        icon = CALLOUT_KIND_ICON.get(icon_key, CALLOUT_KIND_ICON["default"])
        html = (
            f'<div class="{klass}">'
            f'<div class="callout-icon">{icon}</div>'
            f'<div class="callout-body">'
            f'<div class="callout-title">{title}</div>'
            f'{body_html}'
            f'</div>'
            f'</div>'
        )
        marker = f"<!--CALLOUT-{len(markers)}-->"
        markers[marker] = html
        # Return marker on its own paragraph so the markdown parser leaves it alone.
        return f"\n\n{marker}\n\n"

    new_text = CALLOUT_BLOCK_RE.sub(repl, text)
    return new_text, markers


def md_to_html(text: str):
    text_with_markers, callout_markers = replace_callouts(text)
    extensions = [
        "fenced_code",
        "tables",
        TocExtension(toc_depth="2-3", baselevel=1, permalink=False),
    ]
    md = markdown.Markdown(extensions=extensions, output_format="html5")
    html = md.convert(text_with_markers)
    # Substitute callout markers back into the rendered HTML.
    for marker, callout_html in callout_markers.items():
        # Markers may have been wrapped in <p>…</p> by the parser when on their
        # own paragraph; strip the wrapping if present.
        html = html.replace(f"<p>{marker}</p>", callout_html)
        html = html.replace(marker, callout_html)
    toc_tokens = getattr(md, "toc_tokens", []) or []
    return html, toc_tokens


# ---------- Templates ----------

PAGE_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b0d12" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<title>{title} — {site_name}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title} — {site_name}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<link rel="icon" type="image/svg+xml" href="{root}assets/img/favicon.svg">
<link rel="stylesheet" href="{root}assets/css/style.css">
<script>
  // Apply theme before render to prevent flash
  (function() {{
    try {{
      var t = localStorage.getItem('tid-theme');
      if (!t) t = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', t);
    }} catch (e) {{}}
  }})();
</script>
</head>
<body data-site-root="{root}">
<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{root}">
      <span class="brand-mark">π</span>
      <span class="brand-text">
        <span>{site_name}</span>
        <small>{site_subtitle}</small>
      </span>
    </a>
    <span class="header-spacer"></span>

    <div class="header-search">
      <svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
      </svg>
      <input type="search" class="search-input" placeholder="Search lessons…  (⌘K)" aria-label="Search">
      <div class="search-results" role="listbox" aria-label="Search results"></div>
    </div>

    <div class="header-actions">
      <button class="icon-btn menu-btn" type="button" data-action="toggle-menu" aria-label="Toggle navigation">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
      <a class="icon-btn" href="https://github.com/" aria-label="GitHub repository" rel="noopener" target="_blank">
        <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 .3a12 12 0 00-3.79 23.4c.6.11.82-.26.82-.58v-2c-3.34.72-4.04-1.42-4.04-1.42-.55-1.39-1.34-1.76-1.34-1.76-1.1-.75.08-.74.08-.74 1.21.09 1.85 1.24 1.85 1.24 1.07 1.84 2.81 1.31 3.5 1 .11-.78.42-1.31.76-1.61-2.66-.3-5.46-1.33-5.46-5.93 0-1.31.47-2.38 1.24-3.22-.13-.3-.54-1.52.12-3.18 0 0 1-.32 3.3 1.23a11.4 11.4 0 016 0c2.3-1.55 3.3-1.23 3.3-1.23.66 1.66.25 2.88.12 3.18.77.84 1.24 1.91 1.24 3.22 0 4.61-2.81 5.62-5.49 5.92.43.37.81 1.1.81 2.22v3.29c0 .32.22.7.83.58A12 12 0 0012 .3"/></svg>
      </a>
      <button class="icon-btn" type="button" data-action="toggle-theme" aria-label="Toggle theme">
        <svg class="theme-icon-light" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"/></svg>
        <svg class="theme-icon-dark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><line x1="12" y1="2" x2="12" y2="4"/><line x1="12" y1="20" x2="12" y2="22"/><line x1="4.93" y1="4.93" x2="6.34" y2="6.34"/><line x1="17.66" y1="17.66" x2="19.07" y2="19.07"/><line x1="2" y1="12" x2="4" y2="12"/><line x1="20" y1="12" x2="22" y2="12"/><line x1="4.93" y1="19.07" x2="6.34" y2="17.66"/><line x1="17.66" y1="6.34" x2="19.07" y2="4.93"/></svg>
      </button>
    </div>
  </div>
</header>

<div class="layout{layout_modifier}">
  <aside class="sidebar" aria-label="Course navigation">
    {sidebar}
  </aside>

  <main class="main{main_modifier}" id="main">
    {main}
  </main>

  {toc_aside}
</div>

<footer class="site-footer">
  <div class="footer-inner">
    <div>© {year} {site_name}. Open educational resource.</div>
    <div class="footer-links">
      <a href="{root}">Home</a>
      <a href="{root}operators/">Get started</a>
      <a href="{root}python-problems/">Practice problems</a>
    </div>
  </div>
</footer>

<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-core.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-clike.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-python.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-markup.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-markdown.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-bash.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/prismjs@1.29.0/components/prism-latex.min.js" defer></script>
<script src="{root}assets/js/main.js" defer></script>
</body>
</html>
"""


def render_sidebar(nav: dict, current_url: str | None) -> str:
    parts = []
    for section in nav["sections"]:
        items = []
        for i, page in enumerate(section["pages"], 1):
            is_active = current_url == page["url"]
            cls = "sidebar-link" + (" is-active" if is_active else "")
            items.append(
                f'<li><a class="{cls}" href="{page["url"]}">'
                f'<span class="sidebar-num">{i}</span>'
                f'<span class="sidebar-text">{page["title"]}</span>'
                f'</a></li>'
            )
        parts.append(
            '<div class="sidebar-section">'
            f'<h3 class="sidebar-title">{section["title"]}</h3>'
            f'<ul class="sidebar-list">{"".join(items)}</ul>'
            '</div>'
        )
    return "\n".join(parts)


def render_toc(toc_tokens) -> str:
    if not toc_tokens:
        return ""
    items = []
    for tok in toc_tokens:
        items.append(
            f'<li><a class="toc-link" href="#{tok["id"]}">{tok["name"]}</a></li>'
        )
        for child in tok.get("children", []):
            items.append(
                f'<li class="toc-h3"><a class="toc-link" href="#{child["id"]}">{child["name"]}</a></li>'
            )
    return (
        '<aside class="toc" aria-label="On this page">'
        '<div class="toc-title">On this page</div>'
        f'<ul class="toc-list">{"".join(items)}</ul>'
        '</aside>'
    )


def render_lesson_main(meta: dict, html_body: str, prev_page, next_page, all_pages, base_path: str = "/") -> str:
    section_title = meta.get("section", "")
    title = meta.get("title", "Untitled")
    eyebrow = (
        f'<div class="lesson-eyebrow">{section_title}</div>'
        if section_title else ""
    )
    breadcrumb = (
        '<nav class="breadcrumbs" aria-label="Breadcrumb">'
        f'<a href="{base_path}">Home</a>'
        f'<span class="breadcrumbs-sep">›</span>'
        f'<span>{section_title}</span>'
        f'<span class="breadcrumbs-sep">›</span>'
        f'<span>{title}</span>'
        '</nav>'
    )

    nav_items = []
    if prev_page:
        nav_items.append(
            f'<a class="lesson-nav-item lesson-nav-item--prev" href="{prev_page["url"]}">'
            f'  <div class="lesson-nav-label">← Previous</div>'
            f'  <div class="lesson-nav-title">{prev_page["title"]}</div>'
            f'</a>'
        )
    else:
        nav_items.append('<span class="lesson-nav-item lesson-nav-item--empty"></span>')
    if next_page:
        nav_items.append(
            f'<a class="lesson-nav-item lesson-nav-item--next" href="{next_page["url"]}">'
            f'  <div class="lesson-nav-label">Next →</div>'
            f'  <div class="lesson-nav-title">{next_page["title"]}</div>'
            f'</a>'
        )
    else:
        nav_items.append('<span class="lesson-nav-item lesson-nav-item--empty"></span>')

    return (
        f'{breadcrumb}'
        f'<article class="content">'
        f'  {eyebrow}'
        f'  <h1>{title}</h1>'
        f'  {html_body}'
        f'  <nav class="lesson-nav" aria-label="Lesson navigation">{"".join(nav_items)}</nav>'
        f'</article>'
    )


def render_landing_main(nav, base_path: str = "/") -> str:
    cards = []
    for s in nav["sections"]:
        first_page_url = s["pages"][0]["url"] if s["pages"] else base_path
        cards.append(f'''
        <a class="section-card" href="{first_page_url}">
          <div class="section-card-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="{s["icon"]}"/>
            </svg>
          </div>
          <h3 class="section-card-title">{s["title"]}</h3>
          <p class="section-card-desc">{s["description"]}</p>
          <div class="section-card-pages">{len(s["pages"])} {"lesson" if len(s["pages"]) == 1 else "lessons"}</div>
        </a>''')

    return f'''
    <section class="hero">
      <span class="hero-badge">Open textbook · {sum(len(s["pages"]) for s in nav["sections"])} lessons</span>
      <h1 class="hero-title">{nav["site_subtitle"]}</h1>
      <p class="hero-tagline">A modern, hands-on introduction to data science: from formatting your first notebook to writing simulations and reading charts critically. Built for high-school and early-college learners.</p>
      <a class="hero-cta" href="{base_path}notebook/">
        Start with notebooks
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" width="16" height="16"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>
      </a>
      <a class="hero-cta-secondary" href="{base_path}python-problems/">Browse problems →</a>
    </section>

    <section class="section-grid">{"".join(cards)}</section>
    '''


# ---------- Build ----------

def build():
    nav = json.loads(NAV_FILE.read_text(encoding="utf-8"))
    site_name = nav["site_name"]
    site_subtitle = nav["site_subtitle"]
    site_url = os.environ.get("SITE_URL", nav["site_url"]).rstrip("/")
    year = "2026"

    base_path = os.environ.get("BASE_PATH", "/").strip()
    if not base_path.startswith("/"):
        base_path = "/" + base_path
    if not base_path.endswith("/"):
        base_path = base_path + "/"

    # Re-prefix nav URLs with the base path so internal links resolve when
    # the site is served from a sub-path (e.g. /python/ on github.io).
    for s in nav["sections"]:
        for p in s["pages"]:
            p["url"] = f"{base_path}{p['slug']}/"

    # Flat list of pages in nav order
    all_pages = []
    for s in nav["sections"]:
        for p in s["pages"]:
            all_pages.append(p)
    page_index = {p["slug"]: i for i, p in enumerate(all_pages)}

    # Load all content files
    pages = {}
    for md_file in CONTENT_DIR.glob("*.md"):
        meta, body = parse_front_matter(md_file.read_text(encoding="utf-8"))
        meta["slug"] = meta.get("slug", md_file.stem)
        pages[meta["slug"]] = (meta, body)

    search_entries = []

    # ---- Generate each lesson page ----
    for slug, (meta, body) in pages.items():
        url = f"{base_path}{slug}/"
        html_body, toc_tokens = md_to_html(body)

        # Search index entry
        text_only = re.sub(r"<[^>]+>", " ", html_body)
        text_only = re.sub(r"\s+", " ", text_only).strip()
        search_entries.append({
            "title": meta.get("title", slug),
            "section": meta.get("section", ""),
            "url": url,
            "snippet": text_only[:160] + ("…" if len(text_only) > 160 else ""),
            "body": text_only,
        })

        # Prev/next
        idx = page_index.get(slug, -1)
        prev_page = all_pages[idx - 1] if idx > 0 else None
        next_page = all_pages[idx + 1] if 0 <= idx < len(all_pages) - 1 else None

        sidebar = render_sidebar(nav, url)
        toc_html = render_toc(toc_tokens)
        main_html = render_lesson_main(meta, html_body, prev_page, next_page, all_pages, base_path)

        # Compute description
        first_para = re.search(r"<p>(.+?)</p>", html_body, re.DOTALL)
        description = ""
        if first_para:
            description = re.sub(r"<[^>]+>", "", first_para.group(1))
            description = re.sub(r"\s+", " ", description).strip()
            if len(description) > 160:
                description = description[:160].rsplit(" ", 1)[0] + "…"
        if not description:
            description = f"{meta.get('title', slug)} — {site_subtitle}"

        page_html = PAGE_TEMPLATE.format(
            title=meta.get("title", slug),
            site_name=site_name,
            site_subtitle=site_subtitle,
            description=description,
            canonical=f"{site_url}{url}",
            sidebar=sidebar,
            main=main_html,
            toc_aside=toc_html if toc_tokens else "",
            layout_modifier="" if toc_tokens else " layout--no-toc",
            main_modifier="",
            year=year,
            root=base_path,
        )

        out_dir = ROOT / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")

    # ---- Landing page ----
    sidebar = render_sidebar(nav, base_path)
    main_html = render_landing_main(nav, base_path)
    description = "An open, modern textbook introducing data science through Python. From notebooks and Markdown to loops, conditionals, and Monte-Carlo simulations."
    landing_html = PAGE_TEMPLATE.format(
        title=site_subtitle,
        site_name=site_name,
        site_subtitle=site_subtitle,
        description=description,
        canonical=f"{site_url}{base_path}",
        sidebar=sidebar,
        main=main_html,
        toc_aside="",
        layout_modifier=" layout--no-toc",
        main_modifier=" main--landing",
        year=year,
        root=base_path,
    )
    (ROOT / "index.html").write_text(landing_html, encoding="utf-8")

    # ---- /home/ alias ----
    home_dir = ROOT / "home"
    home_dir.mkdir(parents=True, exist_ok=True)
    (home_dir / "index.html").write_text(landing_html, encoding="utf-8")

    # ---- 404 page ----
    not_found_main = f'''
    <section class="hero">
      <span class="hero-badge">404</span>
      <h1 class="hero-title">Page not found</h1>
      <p class="hero-tagline">The page you're looking for doesn't exist (anymore?). Try the table of contents on the left, or jump back to the homepage.</p>
      <a class="hero-cta" href="{base_path}">← Back to home</a>
    </section>
    '''
    not_found_html = PAGE_TEMPLATE.format(
        title="Not found",
        site_name=site_name,
        site_subtitle=site_subtitle,
        description="Page not found.",
        canonical=f"{site_url}{base_path}404",
        sidebar=sidebar,
        main=not_found_main,
        toc_aside="",
        layout_modifier=" layout--no-toc",
        main_modifier=" main--landing",
        year=year,
        root=base_path,
    )
    (ROOT / "404.html").write_text(not_found_html, encoding="utf-8")

    # ---- Search index ----
    search_path = ROOT / "assets" / "js" / "search-index.json"
    search_path.parent.mkdir(parents=True, exist_ok=True)
    search_path.write_text(
        json.dumps(search_entries, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    # ---- sitemap.xml ----
    sitemap_urls = [f"{site_url}{base_path}"]
    for p in all_pages:
        sitemap_urls.append(f"{site_url}{p['url']}")
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"  <url><loc>{u}</loc></url>" for u in sitemap_urls)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    # ---- robots.txt ----
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {site_url}{base_path}sitemap.xml\n",
        encoding="utf-8",
    )

    print(f"✅ Built {len(pages)} lesson pages + landing + 404")
    print(f"📂 Output: {ROOT}")


if __name__ == "__main__":
    build()
