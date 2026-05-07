# Thinking in Data — data-science-curriculum.org

Open textbook: *A Python Journey from Logic to Insight*. Static site, hosted on GitHub Pages, custom domain `data-science-curriculum.org`.

## Repository layout

```
.
├── index.html              # Landing page (generated)
├── <slug>/index.html       # One folder per lesson (generated)
├── 404.html                # Generated
├── sitemap.xml             # Generated
├── robots.txt              # Generated
├── CNAME                   # Custom-domain config for GitHub Pages
├── .nojekyll               # Disables Jekyll processing
├── assets/
│   ├── css/style.css       # All styles (light + dark theme)
│   ├── js/main.js          # Theme toggle, search, mobile menu, copy buttons, TOC
│   ├── js/search-index.json # Generated search index
│   └── img/favicon.svg
└── _build/                 # NOT served — sources for the build script
    ├── build.py            # Generates the static site from content/
    ├── nav.json            # Site nav and metadata
    └── content/*.md        # One Markdown file per lesson (with front-matter)
```

## Editing content

All lesson content lives in `_build/content/*.md`. Each file uses a small YAML-style header:

```markdown
---
slug: variables
title: Variables and Assignment
section: Python Lessons
section_id: python
order: 2
---

## Section heading

Body content with **Markdown**, `inline code`, fenced code blocks, tables and callouts.

!!! note "Optional title"
    Indented body of the callout.
```

Supported callout kinds: `note`, `warning` / `warn`, `success`, `error`, `info`.

After editing, regenerate the site:

```bash
python3 _build/build.py
```

This rewrites `index.html`, every `<slug>/index.html`, the search index, sitemap, and 404.

## Adding a new lesson

1. Add a new entry under the right section in `_build/nav.json`.
2. Create `_build/content/<slug>.md` with the front-matter shown above.
3. Run `python3 _build/build.py`.
4. Commit and push.

## Local preview

Any static file server works:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deployment to GitHub Pages

1. Create a new repository on GitHub (e.g. `data-science-curriculum`).
2. Push this whole directory to the `main` branch.
3. In **Settings → Pages**, set the source to **Deploy from a branch**, branch `main`, folder `/ (root)`.
4. Ensure your DNS points `data-science-curriculum.org` to GitHub Pages — the `CNAME` file in this repo handles the GitHub side automatically.

GitHub Pages serves static HTML directly. No build step is required on the GitHub side: the HTML files are already generated.

If you prefer to regenerate on each push, see the optional workflow at `.github/workflows/build.yml` (commented out by default — uncomment if you want CI to run the Python builder before publishing).

## Features

- 100 % static HTML/CSS/JS, no runtime dependencies.
- Light and dark themes, with system-preference auto-detection and persistence.
- In-page table of contents with scroll-spy on every lesson.
- Lesson-level **Previous / Next** navigation.
- Client-side full-text search (Cmd/Ctrl + K), powered by a JSON index.
- Syntax-highlighted code blocks (custom Prism-compatible CSS, no JS dependency).
- Copy-code buttons.
- Responsive layout with mobile drawer navigation.
- Sitemap + robots.txt + Open Graph meta tags for SEO.

## License

Content: choose your own license. Code: MIT (suggested) — see `LICENSE` if added.
