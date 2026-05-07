/* =================================================================
   Thinking in Data — UI behaviour
   ================================================================= */
(function () {
  'use strict';

  /* ---------- Theme toggle ---------- */
  const root = document.documentElement;
  const STORAGE_KEY = 'tid-theme';

  function applyTheme(theme) {
    root.setAttribute('data-theme', theme);
  }

  function getInitialTheme() {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored === 'light' || stored === 'dark') return stored;
    } catch (e) {}
    return window.matchMedia('(prefers-color-scheme: dark)').matches
      ? 'dark'
      : 'light';
  }

  applyTheme(getInitialTheme());

  document.addEventListener('DOMContentLoaded', function () {
    const themeBtn = document.querySelector('[data-action="toggle-theme"]');
    if (themeBtn) {
      themeBtn.addEventListener('click', function () {
        const current = root.getAttribute('data-theme') || 'light';
        const next = current === 'dark' ? 'light' : 'dark';
        applyTheme(next);
        try { localStorage.setItem(STORAGE_KEY, next); } catch (e) {}
      });
    }

    /* ---------- Mobile sidebar toggle ---------- */
    const menuBtn = document.querySelector('[data-action="toggle-menu"]');
    const sidebar = document.querySelector('.sidebar');
    if (menuBtn && sidebar) {
      menuBtn.addEventListener('click', function () {
        sidebar.classList.toggle('is-open');
      });
      // Close on link click
      sidebar.addEventListener('click', function (e) {
        if (e.target.matches('.sidebar-link')) {
          sidebar.classList.remove('is-open');
        }
      });
    }

    /* ---------- Code: copy buttons ---------- */
    document.querySelectorAll('pre > code').forEach(function (codeEl) {
      const pre = codeEl.parentElement;
      if (pre.querySelector('.copy-btn')) return;
      const btn = document.createElement('button');
      btn.className = 'copy-btn';
      btn.type = 'button';
      btn.textContent = 'Copy';
      btn.setAttribute('aria-label', 'Copy code');
      btn.addEventListener('click', function () {
        const text = codeEl.innerText;
        if (navigator.clipboard) {
          navigator.clipboard.writeText(text).then(function () {
            btn.textContent = 'Copied';
            btn.classList.add('is-copied');
            setTimeout(function () {
              btn.textContent = 'Copy';
              btn.classList.remove('is-copied');
            }, 1600);
          });
        }
      });
      pre.appendChild(btn);
    });

    /* ---------- TOC scroll-spy ---------- */
    const tocLinks = document.querySelectorAll('.toc-link');
    if (tocLinks.length > 0) {
      const headings = Array.from(tocLinks)
        .map(function (link) {
          const id = link.getAttribute('href').replace('#', '');
          return document.getElementById(id);
        })
        .filter(Boolean);

      function onScroll() {
        const scrollY = window.scrollY + 120;
        let active = headings[0];
        for (const h of headings) {
          if (h.offsetTop <= scrollY) active = h;
          else break;
        }
        tocLinks.forEach(function (link) {
          link.classList.toggle(
            'is-active',
            active && link.getAttribute('href') === '#' + active.id
          );
        });
      }
      onScroll();
      window.addEventListener('scroll', onScroll, { passive: true });
    }

    /* ---------- Search ---------- */
    const searchInput = document.querySelector('.search-input');
    const searchResults = document.querySelector('.search-results');
    let searchIndex = null;

    function loadSearchIndex() {
      if (searchIndex !== null) return Promise.resolve(searchIndex);
      // Resolve relative to site root (handle subpaths)
      const rootUrl = document.body.getAttribute('data-site-root') || '/';
      return fetch(rootUrl + 'assets/js/search-index.json')
        .then(function (r) { return r.json(); })
        .then(function (data) { searchIndex = data; return data; })
        .catch(function () { searchIndex = []; return []; });
    }

    function renderResults(results, query) {
      if (!results.length) {
        searchResults.innerHTML =
          '<div class="search-empty">No results for "' + escapeHTML(query) + '"</div>';
        return;
      }
      searchResults.innerHTML = results
        .slice(0, 8)
        .map(function (r) {
          return (
            '<a class="search-result" href="' + r.url + '">' +
              '<div class="search-result-section">' + escapeHTML(r.section) + '</div>' +
              '<div class="search-result-title">' + highlight(r.title, query) + '</div>' +
              '<div class="search-result-snippet">' + highlight(r.snippet, query) + '</div>' +
            '</a>'
          );
        })
        .join('');
    }

    function escapeHTML(s) {
      return String(s)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function highlight(text, query) {
      const safe = escapeHTML(text);
      if (!query) return safe;
      const re = new RegExp('(' + escapeRegExp(query) + ')', 'ig');
      return safe.replace(re, '<mark>$1</mark>');
    }

    function escapeRegExp(s) {
      return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }

    function search(query) {
      const q = query.toLowerCase().trim();
      if (q.length < 2) return [];
      const tokens = q.split(/\s+/);
      const scored = searchIndex.map(function (entry) {
        const hay = (entry.title + ' ' + entry.section + ' ' + entry.body).toLowerCase();
        let score = 0;
        let snippet = entry.snippet || '';
        for (const tok of tokens) {
          if (entry.title.toLowerCase().includes(tok)) score += 6;
          if (entry.section.toLowerCase().includes(tok)) score += 2;
          const idx = hay.indexOf(tok);
          if (idx >= 0) {
            score += 1;
            // Snippet around first match in body
            if (snippet === entry.snippet) {
              const bodyIdx = entry.body.toLowerCase().indexOf(tok);
              if (bodyIdx >= 0) {
                const start = Math.max(0, bodyIdx - 40);
                snippet = (start > 0 ? '… ' : '') +
                          entry.body.slice(start, start + 160) +
                          (bodyIdx + 160 < entry.body.length ? ' …' : '');
              }
            }
          }
        }
        return { entry: entry, score: score, snippet: snippet };
      });
      return scored
        .filter(function (s) { return s.score > 0; })
        .sort(function (a, b) { return b.score - a.score; })
        .map(function (s) {
          return Object.assign({}, s.entry, { snippet: s.snippet });
        });
    }

    if (searchInput && searchResults) {
      searchInput.addEventListener('focus', loadSearchIndex);
      searchInput.addEventListener('input', function () {
        const q = searchInput.value;
        if (q.length < 2) {
          searchResults.classList.remove('is-open');
          return;
        }
        loadSearchIndex().then(function () {
          renderResults(search(q), q);
          searchResults.classList.add('is-open');
        });
      });
      searchInput.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') {
          searchInput.value = '';
          searchResults.classList.remove('is-open');
          searchInput.blur();
        }
      });
      document.addEventListener('click', function (e) {
        if (!searchInput.contains(e.target) && !searchResults.contains(e.target)) {
          searchResults.classList.remove('is-open');
        }
      });
      // Cmd/Ctrl + K shortcut
      document.addEventListener('keydown', function (e) {
        if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
          e.preventDefault();
          searchInput.focus();
        }
      });
    }

    /* ---------- Exercise gallery filters ---------- */
    const exGrid = document.getElementById('ex-grid');
    if (exGrid) {
      const cards = Array.from(exGrid.querySelectorAll('.ex-card'));
      const searchInput = document.getElementById('ex-search');
      const clearBtn = document.getElementById('ex-clear');
      const counter = document.getElementById('ex-counter');
      const empty = document.getElementById('ex-empty');
      const catBtns = Array.from(document.querySelectorAll('.ex-cat'));
      const tagBtns = Array.from(document.querySelectorAll('.ex-tag-btn'));

      const STATE_KEY = 'tid-ex-state';
      const state = {
        cat: 'all',
        tags: new Set(),
        q: ''
      };

      // Restore from URL hash, then localStorage
      function loadState() {
        const hash = window.location.hash.replace(/^#/, '');
        if (hash) {
          const params = new URLSearchParams(hash);
          if (params.has('cat')) state.cat = params.get('cat');
          if (params.has('tags')) {
            params.get('tags').split(',').filter(Boolean).forEach(t => state.tags.add(t));
          }
          if (params.has('q')) state.q = params.get('q');
          if (params.has('id')) {
            // Jump to a specific exercise
            const id = params.get('id');
            requestAnimationFrame(() => {
              const target = exGrid.querySelector(`.ex-card[data-id="${id}"]`);
              if (target) target.scrollIntoView({behavior: 'smooth', block: 'start'});
            });
          }
        } else {
          try {
            const saved = JSON.parse(localStorage.getItem(STATE_KEY) || '{}');
            if (saved.cat) state.cat = saved.cat;
            if (Array.isArray(saved.tags)) saved.tags.forEach(t => state.tags.add(t));
          } catch (e) {}
        }
      }

      function saveState() {
        try {
          localStorage.setItem(STATE_KEY, JSON.stringify({
            cat: state.cat, tags: Array.from(state.tags)
          }));
        } catch (e) {}
        // Also update the URL hash for shareable views
        const params = new URLSearchParams();
        if (state.cat !== 'all') params.set('cat', state.cat);
        if (state.tags.size) params.set('tags', Array.from(state.tags).join(','));
        if (state.q) params.set('q', state.q);
        const hash = params.toString();
        const newUrl = hash ? '#' + hash : window.location.pathname + window.location.search;
        history.replaceState(null, '', newUrl);
      }

      function syncUI() {
        catBtns.forEach(b => b.classList.toggle('is-active', b.dataset.cat === state.cat));
        tagBtns.forEach(b => b.classList.toggle('is-active', state.tags.has(b.dataset.tag)));
        if (searchInput && searchInput.value !== state.q) searchInput.value = state.q;
      }

      function applyFilter() {
        const q = state.q.trim().toLowerCase();
        const tokens = q.split(/\s+/).filter(Boolean);
        const perCatCount = {};
        let visibleCount = 0;
        // First pass: visibility decision + count visible per category
        for (const card of cards) {
          const cardCat = card.dataset.cat;
          const cardTags = (card.dataset.tags || '').split(' ').filter(Boolean);
          const search = card.dataset.search || '';

          let visible = true;
          if (state.cat !== 'all' && cardCat !== state.cat) visible = false;
          if (visible && state.tags.size) {
            // Match if card has at least one of the active tags
            let any = false;
            for (const t of state.tags) {
              if (cardTags.includes(t)) { any = true; break; }
            }
            if (!any) visible = false;
          }
          if (visible && tokens.length) {
            for (const tok of tokens) {
              if (!search.includes(tok)) { visible = false; break; }
            }
          }
          card.hidden = !visible;
          if (visible) {
            visibleCount++;
            perCatCount[cardCat] = (perCatCount[cardCat] || 0) + 1;
            // Re-number within current view
            const numEl = card.querySelector('.ex-num-n');
            if (numEl) numEl.textContent = '#' + perCatCount[cardCat];
          }
        }
        // Update counter
        if (counter) {
          if (visibleCount === cards.length) {
            counter.textContent = `Showing all ${cards.length} exercises`;
          } else if (visibleCount === 0) {
            counter.textContent = 'No matches';
          } else {
            counter.textContent = `Showing ${visibleCount} of ${cards.length} exercises`;
          }
        }
        if (empty) empty.hidden = visibleCount > 0;
      }

      // Wire up the controls
      catBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          state.cat = btn.dataset.cat;
          syncUI(); applyFilter(); saveState();
        });
      });
      tagBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const t = btn.dataset.tag;
          if (state.tags.has(t)) state.tags.delete(t);
          else state.tags.add(t);
          syncUI(); applyFilter(); saveState();
        });
      });
      // Click on a tag chip inside a card → toggle that tag filter
      exGrid.addEventListener('click', (e) => {
        const tag = e.target.closest('.ex-tag');
        if (tag && tag.dataset.tag) {
          const t = tag.dataset.tag;
          if (state.tags.has(t)) state.tags.delete(t);
          else state.tags.add(t);
          syncUI(); applyFilter(); saveState();
        }
      });
      if (searchInput) {
        let to;
        searchInput.addEventListener('input', () => {
          state.q = searchInput.value;
          clearTimeout(to);
          to = setTimeout(() => { applyFilter(); saveState(); }, 80);
        });
        document.addEventListener('keydown', (e) => {
          if (e.key === '/' && document.activeElement !== searchInput) {
            e.preventDefault();
            searchInput.focus();
          }
        });
      }
      if (clearBtn) {
        clearBtn.addEventListener('click', () => {
          state.cat = 'all';
          state.tags.clear();
          state.q = '';
          if (searchInput) searchInput.value = '';
          syncUI(); applyFilter(); saveState();
        });
      }

      loadState();
      syncUI();
      applyFilter();
    }

    /* ---------- MathJax / KaTeX rendering hint ---------- */
    if (window.renderMathInElement) {
      window.renderMathInElement(document.body, {
        delimiters: [
          { left: '$$', right: '$$', display: true },
          { left: '$', right: '$', display: false }
        ],
        throwOnError: false
      });
    }
  });
})();
