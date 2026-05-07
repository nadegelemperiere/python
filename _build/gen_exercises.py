#!/usr/bin/env python3
"""Generate variables-exercises.md from exercises.json.

Output is interactive: each exercise becomes an <article> card with
data-cat / data-tags / data-search attributes. A filter UI sits on top.
Numbering is automatic — exercises are numbered 1..N within their
category (the original IDs are kept as a small "ID #001" label).
"""
from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_build" / "content_raw" / "exercises.json"
OUT = ROOT / "_build" / "content" / "variables-exercises.md"

# Category prefix → (slug, label, blurb)
CATEGORIES = [
    ("0", "operators", "Operators and types",
     "Practice with numeric / string types, arithmetic, integer division, modulo."),
    ("1", "variables", "Variables and Assignment",
     "Naming, reassignment, tracing, and word problems with raw data."),
    ("2", "functions", "Functions",
     "Define, call, compose. Parameters, return values, decomposition."),
    ("3", "conditionals", "Booleans and Conditionals",
     "Boolean expressions, if/elif/else, ordering of branches."),
    ("4", "bounded-loops", "Bounded Loops",
     "for-loops with range(); accumulators; loop variables."),
    ("5", "unbounded-loops", "Unbounded Loops",
     "while-loops, search until convergence, simulation."),
]
# Known tags (used to seed the chip bar)
KNOWN_TAGS = ["type", "calculation", "formula", "word", "tracing", "code", "debugging"]


def render_md(text: str) -> str:
    """Render a small markdown snippet (used inside each exercise body)."""
    return markdown.markdown(
        text,
        extensions=["fenced_code", "tables"],
        output_format="html5",
    )


def looks_like_code(s: str) -> bool:
    if "\n" not in s:
        return False
    if re.search(r"^\s*[a-zA-Z_]\w*\s*=", s, re.MULTILINE):
        return True
    if "def " in s or "for " in s or "while " in s or "print(" in s:
        return True
    return False


def format_table(rows):
    if not rows or not rows[0]:
        return ""
    parts = ["<table>", "  <thead><tr>"]
    for cell in rows[0]:
        parts.append(f"<th>{escape(cell or '·')}</th>")
    parts.append("</tr></thead>")
    parts.append("<tbody>")
    for row in rows[1:]:
        parts.append("<tr>")
        for cell in row:
            parts.append(f"<td>{escape(cell or '·')}</td>")
        parts.append("</tr>")
    parts.append("</tbody></table>")
    return "".join(parts)


def cleanup_text(text: str, has_table: bool) -> str:
    """Strip the inline tab-separated table representation if a structured
    table is rendered alongside.

    The original DOM exposes the table both as <table> *and* as flat tab-
    delimited text. We drop the tab block AND any orphan rows that follow
    it (cells that lost their tab when the row had a single column).
    """
    if not has_table:
        return text
    lines = text.splitlines()
    out = []
    in_table = False
    for line in lines:
        if "\t" in line:
            in_table = True
            continue
        # While in a table, also drop lines that look like a single numeric / short
        # data cell (likely a row that lost its trailing tab in extraction).
        if in_table and line.strip() and len(line.strip()) <= 30 and \
                not re.search(r"[.!?]\s*$", line.strip()) and \
                not line.lstrip().startswith(("Reproduce", "Use", "Indicate", "Replace", "Add", "Run")):
            continue
        if in_table and not line.strip():
            # Allow blank lines: they mark the end of the orphan table block
            in_table = False
            continue
        out.append(line)
    return "\n".join(out).strip()


def render_exercise(ex, num_in_cat, cat_slug, cat_label) -> str:
    eid = ex["id"]
    tags = [t.strip() for t in ex["tags"].split(",") if t.strip()]
    raw_text = cleanup_text(ex["text"] or "", bool(ex["tables"]))
    body_html = render_md(raw_text.strip()) if raw_text.strip() else ""

    tables_html = "".join(format_table(t) for t in (ex["tables"] or []))

    seen = set()
    code_html = ""
    for code in ex["codes"] or []:
        code = (code or "").strip()
        if not code or code in seen:
            continue
        if not looks_like_code(code) and "\n" not in code:
            continue
        seen.add(code)
        code_html += f'<pre><code class="language-python">{escape(code)}</code></pre>'

    body = body_html + tables_html + code_html

    tag_chips = "".join(
        f'<span class="ex-tag" data-tag="{escape(t)}">{escape(t)}</span>'
        for t in tags
    )
    search = " ".join([raw_text, " ".join(tags), eid, cat_label]).lower()
    search = re.sub(r"\s+", " ", search)

    return (
        f'<article class="ex-card" '
        f'data-cat="{cat_slug}" data-tags="{escape(" ".join(tags))}" '
        f'data-id="{eid}" data-search="{escape(search)}">'
        f'<header class="ex-card-header">'
        f'<div class="ex-card-title">'
        f'<span class="ex-num">{escape(cat_label)} <span class="ex-num-n">#{num_in_cat}</span></span>'
        f'<span class="ex-id">id #{eid}</span>'
        f'</div>'
        f'<div class="ex-tags-row">{tag_chips}</div>'
        f'</header>'
        f'<div class="ex-card-body">{body}</div>'
        f'</article>'
    )


def main():
    data = json.loads(DATA.read_text())

    by_cat = {}
    for ex_arr in data:
        eid, tags, text, tables, codes = ex_arr
        ex = {"id": eid, "tags": tags, "text": text or "",
              "tables": tables or [], "codes": codes or []}
        by_cat.setdefault(eid[0], []).append(ex)

    total = sum(len(v) for v in by_cat.values())

    tag_counts = {t: 0 for t in KNOWN_TAGS}
    for items in by_cat.values():
        for ex in items:
            for t in (ex["tags"] or "").split(","):
                t = t.strip()
                if t in tag_counts:
                    tag_counts[t] += 1

    cat_meta = []
    for prefix, slug, label, blurb in CATEGORIES:
        cat_meta.append({
            "slug": slug, "label": label, "blurb": blurb,
            "count": len(by_cat.get(prefix, []))
        })

    parts = [
        '<div class="ex-toolbar">',
        '  <div class="ex-search-wrap">',
        '    <svg class="ex-search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
        '    <input id="ex-search" type="search" placeholder="Search by number, topic, code…" aria-label="Search exercises">',
        '    <button id="ex-clear" class="ex-clear" type="button" aria-label="Clear filters">Reset</button>',
        '  </div>',
        f'  <div class="ex-counter" id="ex-counter">Showing all {total} exercises</div>',
        '  <div class="ex-cats" role="tablist" aria-label="Filter by category">',
        f'    <button class="ex-cat is-active" data-cat="all" type="button">All <span class="ex-cat-n">{total}</span></button>',
    ]
    for c in cat_meta:
        parts.append(
            f'    <button class="ex-cat" data-cat="{c["slug"]}" type="button" title="{escape(c["blurb"])}">'
            f'{escape(c["label"])} <span class="ex-cat-n">{c["count"]}</span></button>'
        )
    parts.append('  </div>')
    parts.append('  <div class="ex-tagbar" aria-label="Filter by tag">')
    for t in KNOWN_TAGS:
        if tag_counts[t] == 0:
            continue
        parts.append(
            f'    <button class="ex-tag-btn" data-tag="{t}" type="button">'
            f'{t} <span class="ex-cat-n">{tag_counts[t]}</span></button>'
        )
    parts.extend(['  </div>', '</div>', '', '<div class="ex-grid" id="ex-grid">'])

    for prefix, slug, label, _blurb in CATEGORIES:
        items = by_cat.get(prefix, [])
        for n, ex in enumerate(items, start=1):
            parts.append(render_exercise(ex, n, slug, label))

    parts.extend([
        '</div>',
        '<div class="ex-empty" id="ex-empty" hidden>',
        '  <p>No exercise matches your filters. Try removing a tag or clearing the search.</p>',
        '</div>',
    ])

    body_html = "\n".join(parts)

    md = []
    md.append("---")
    md.append("slug: variables-exercises")
    md.append("title: Exercises — Python fundamentals")
    md.append("section: Python Lessons")
    md.append("section_id: python")
    md.append("order: 7")
    md.append("---")
    md.append("")
    md.append(f"This page collects **{total} short exercises** organised by topic. Use the search box to find an exercise by keyword, click a category to focus on a chapter, or pick tags to combine criteria.")
    md.append("")
    md.append('!!! warning "Read-only by default"')
    md.append("    The Colab notebooks linked from this textbook open as **read-only**. Save a copy in your Drive (**File → Save a copy in Drive**) so your work is preserved and can be submitted through Classroom later.")
    md.append("")
    md.append(body_html)

    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes), {total} exercises across {len(CATEGORIES)} categories.")


if __name__ == "__main__":
    main()
