# Publishing the frontend guide

Edit `guides/cinematic-frontend-not-slop.md` for the article and the root `llms.txt` for the catalog. The existing guide path is retained so older GitHub links continue to work.

Generate the companion website files with Python 3 and an authenticated GitHub CLI:

```bash
python3 scripts/build-frontend-guide.py
python3 scripts/build-frontend-guide.py --check
python3 scripts/build-contributor-page.py
python3 scripts/build-contributor-page.py --check
```

The script uses GitHub's Markdown renderer, then writes a complete static HTML page at `docs/frontend-design/index.html`, a Markdown version with absolute repository links at `docs/frontend-design.md` and the machine-readable catalog at `docs/llms.txt`. It does not fetch or execute code from the resources listed in the guide.

Commit the source and generated files together. The repository's existing GitHub Pages configuration publishes `main:/docs`; no new runtime or server is required. `--check` runs locally without a network request and fails when the source, renderer or published copies have changed without regeneration.

The HTML page links to its canonical URL, Markdown source and related indexes. Its content and section navigation do not require JavaScript. Keep new guide links in the root README, guides/tools/skills indexes, website homepage, machine-readable catalog and sitemap as appropriate.

The contributor page is generated from the root `CONTRIBUTING.md`. Rebuild it after changing contribution rules or its renderer. It uses the same GitHub Markdown API as the frontend guide; the `--check` command is local. New Markdown guides remain available on GitHub; add a renderer and sitemap entry separately when publishing an HTML version.

## Topic pages

`scripts/build-topic-pages.py` publishes the skills index and selected topic pages as HTML under `docs/`: `agent-skills/`, `claude-animation-skills/`, `seo-geo-skills/` and `marketing-skills/`. The `PAGES` table at the top of the script maps each Markdown source to its site path and meta description; add a row there to publish another page.

```bash
python3 scripts/build-topic-pages.py
python3 scripts/build-topic-pages.py --check
```

The pages share `docs/topic.css` and `docs/topic.js` (hand-written, not generated) and the homepage's look: dark ground, Space Grotesk, JetBrains Mono and the teal action colour. Settings per page (headline lines, lead, the repository shown in the install terminal, an optional statement) live in the `PAGES` table. The build turns skill lists into cards, the first "I want / You want" table into the scroll moment, `###` sections on pages marked `entries` into two-column entries, FAQ paragraphs into open question rows and code blocks into blocks with a copy button.

Motion follows three layers only: the hero enters once on load, one moment per page reacts to scrolling (task rows or the statement's words light up as they reach the middle of the screen), and links, buttons and cards answer the pointer. Nothing else fades in on scroll, and under `prefers-reduced-motion` everything is shown at rest. Without JavaScript every page is complete and readable.

Each page gets a canonical URL, Open Graph tags and JSON-LD: Article, BreadcrumbList, FAQPage built from the page's `## FAQ` section (bold question, answer on the next line), and an ItemList of the GitHub repositories it links. Links to another published page point to its site URL; other repository links point to GitHub. The script also adds or updates each page's entry in `docs/sitemap.xml`.

It renders with `gh api markdown` when the GitHub CLI is available and falls back to the Python `markdown` package (`pip install markdown`) otherwise. `--check` compares a source hash and needs neither.
