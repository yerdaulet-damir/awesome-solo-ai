"""Publish selected Markdown pages as designed HTML topic pages under docs/.

Each page shares docs/topic.css and docs/topic.js with the others: a hero with an install
terminal (one command, five agents), skill lists set as cards, one scroll moment (a task table
or a statement that lights up as it reaches the middle of the screen), open FAQs, and JSON-LD
(Article, BreadcrumbList, FAQPage from the page's "## FAQ" section, ItemList of linked GitHub
repositories). Rendering uses `gh api markdown` when gh is available and authenticated,
otherwise the Python `markdown` package.

    python3 scripts/build-topic-pages.py           # build
    python3 scripts/build-topic-pages.py --check   # fail if any page is stale
"""
import argparse
import hashlib
import html
import json
import posixpath
import re
import shutil
import subprocess
from datetime import date, datetime
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://yerdaulet-damir.github.io/awesome-solo-ai/'
REPOSITORY = 'https://github.com/yerdaulet-damir/awesome-solo-ai'
CONTRIBUTE = f'{REPOSITORY}/blob/main/CONTRIBUTING.md'
ASSETS = ['docs/topic.css', 'docs/topic.js']

# Markdown source -> page settings. h1 lines are (text, quiet); a quiet line is set in grey.
PAGES = {
    'skills/README.md': {
        'slug': 'agent-skills', 'label': 'Agent skills', 'nav': 'Skills',
        'description': 'Agent skills (SKILL.md) by task for Claude Code, Codex, Gemini CLI and Cursor: SEO and GEO, copywriting and editing, animation, video, design, code quality, security and token cost.',
        'h1': [('Agent skills,', False), ('sorted by task.', True)],
        'lead': 'Find a skill by the job you need done: SEO, copywriting, animation, video, design, security or code. Every entry links its source, and most install into Claude Code, Codex, Gemini CLI, Cursor or Copilot with one command.',
        'repo': 'Leonxlnx/taste-skill',
    },
    'distribution/seo-geo-tools.md': {
        'slug': 'seo-geo-skills', 'label': 'SEO and GEO skills', 'nav': 'SEO & GEO',
        'description': 'SEO and GEO skills for Claude Code, Codex and Cursor (claude-seo, geo-seo-claude, seo-skills), AI search citation trackers, llms.txt and schema tools, with an SEO vs GEO vs AEO FAQ.',
        'h1': [('Rank in Google.', False), ('Get cited by AI.', True)],
        'lead': 'Open-source skills that audit a site for search engines and for AI answers, and trackers that show whether ChatGPT, Perplexity and Gemini cite you.',
        'repo': 'Illyism/seo-skills',
        'statement': 'Google ranks pages. ChatGPT and Perplexity quote sentences. A useful audit checks a site for both.',
    },
    'skills/claude-animation-skills.md': {
        'slug': 'claude-animation-skills', 'label': 'AI animation skills', 'nav': 'Animation',
        'description': 'Animation skills for Claude Code, Codex and other agents: anidoodle, motion-skills, video-shotcraft, Remotion, stickman and explainer skills compared, with install commands and requirements.',
        'h1': [('Animation,', False), ('drawn in code.', True)],
        'lead': 'Skills that make illustrations, loops, promos and explainers as code and render them to PNG, GIF, MP4 or HTML. Compared by what they make, with install commands and what each one needs.',
        'repo': 'Vincentwei1021/video-shotcraft', 'entries': True,
    },
    'distribution/marketing-from-claude.md': {
        'slug': 'marketing-skills', 'label': 'Marketing and copywriting skills', 'nav': 'Marketing',
        'description': 'Marketing and copywriting skills for Claude Code, Codex and Cursor: marketingskills, boring-marketing-skills, ai-copywriter, opc-skills, ASO skills and MCP servers for live data.',
        'h1': [('Marketing skills', False), ('for your agent.', True)],
        'lead': 'Skills for landing-page copy, positioning, ads, app stores and launches, and the MCP servers that give them live search and SEO data.',
        'repo': 'coreyhaines31/marketingskills',
        'statement': 'A writing skill drafts the page. An editing skill cuts every line a competitor could also say. Run both before anything ships.',
    },
}
AGENTS = [('Claude Code', 'claude-code', '.claude/skills/'), ('Codex', 'codex', '.agents/skills/'),
          ('Gemini CLI', 'gemini-cli', '.agents/skills/'), ('Cursor', 'cursor', '.agents/skills/'),
          ('Copilot', 'github-copilot', '.agents/skills/')]
TAGS = {'🔓': 'Open', '🧩': 'MCP', '🆓': 'Free', '🔌': 'API'}
AUTHOR = {'@type': 'Person', 'name': 'Yerdaulet Damir', 'url': 'https://yerdaulet.xyz'}
ARROW = '<svg class="arrow" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 11 11 3M5 3h6v6" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
BTN_ARROW = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'


def esc(text):
    return html.escape(text, quote=True)


def plain(fragment):
    return html.unescape(re.sub(r'<[^>]+>', '', fragment)).strip()


def github_slug(text):
    return re.sub(r'[^\w\- ]', '', plain(text).lower()).replace(' ', '-')


def resolve(target, source):
    """Map a link in `source` to a site page, a GitHub URL or leave it as is."""
    parts = urlsplit(target)
    if parts.scheme or parts.netloc or target.startswith('#') or target.startswith('mailto:'):
        return target
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), parts.path))
    fragment = '#' + parts.fragment if parts.fragment else ''
    if path in PAGES:
        return f'../{PAGES[path]["slug"]}/{fragment}'
    if path == 'README.md':
        return f'{REPOSITORY}{fragment}'
    if path == 'guides/cinematic-frontend-not-slop.md':
        return f'../frontend-design/{fragment}'
    kind = 'tree' if not Path(path).suffix else 'blob'
    return f'{REPOSITORY}/{kind}/main/{path}{fragment}'


def render(markdown_text):
    if shutil.which('gh'):
        payload = json.dumps({'text': markdown_text, 'mode': 'gfm', 'context': 'yerdaulet-damir/awesome-solo-ai'})
        result = subprocess.run(['gh', 'api', 'markdown', '--input', '-'], input=payload, text=True, capture_output=True)
        if result.returncode == 0:
            return result.stdout
    import markdown
    return markdown.markdown(markdown_text, extensions=['tables', 'fenced_code', 'sane_lists'])


def faq_entries(markdown_text):
    match = re.search(r'(?ms)^## FAQ\n(.*?)(?=^## |^---|\Z)', markdown_text)
    if not match:
        return []
    entries = []
    for question, answer in re.findall(r'\*\*(.+?)\*\*\n(.+?)(?=\n\n|\Z)', match.group(1), flags=re.S):
        answer = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', answer).replace('`', '').strip()
        entries.append({'@type': 'Question', 'name': question.strip(),
                        'acceptedAnswer': {'@type': 'Answer', 'text': answer}})
    return entries


def repositories(markdown_text):
    seen = []
    for owner, repo in re.findall(r'\]\(https://github\.com/([\w.-]+)/([\w.-]+)[/)#]', markdown_text):
        name = f'{owner}/{repo}'
        if name != 'yerdaulet-damir/awesome-solo-ai' and name not in seen:
            seen.append(name)
    return [{'@type': 'ListItem', 'position': i + 1, 'name': name, 'url': f'https://github.com/{name}'}
            for i, name in enumerate(seen)]


def digest_for(source):
    data = (ROOT / source).read_bytes() + Path(__file__).read_bytes()
    for asset in ASSETS:
        data += (ROOT / asset).read_bytes()
    return hashlib.sha256(data).hexdigest()


def asset_version():
    return hashlib.sha256(b''.join((ROOT / a).read_bytes() for a in ASSETS)).hexdigest()[:10]


# ---------- body transforms ----------

def owner_label(href):
    parts = urlsplit(href)
    if href.startswith('../'):
        return 'Compared on this site'
    if parts.netloc == 'github.com':
        segments = [s for s in parts.path.split('/') if s]
        if segments[:2] == ['yerdaulet-damir', 'awesome-solo-ai']:
            return 'Reference page'
        return segments[0] if segments else 'github.com'
    return parts.netloc.removeprefix('www.')


def card(item):
    inner = re.sub(r'^\s*<p>|</p>\s*$', '', item.strip(), flags=re.S).strip()
    first = re.match(r'<a href="([^"]+)"[^>]*>(.*?)</a>', inner, flags=re.S)
    if not first:
        return None
    href, title = first.group(1), first.group(2)
    rest = inner[first.end():]
    owner = owner_label(href)
    by = re.match(r'\s*by <a [^>]*>(.*?)</a>,?\s*', rest)
    if by:
        owner, rest = plain(by.group(1)), rest[by.end():]
    tags = []
    licence = re.match(r'\s*\(([A-Za-z0-9.\- ]+?)\)\s*', rest)
    if licence and re.match(r'(MIT|Apache|AGPL|GPL|BSD|MPL)', licence.group(1)):
        tags.append(licence.group(1))
        rest = rest[licence.end():]
    for emoji, label in TAGS.items():
        if emoji in rest:
            tags.append(label)
            rest = rest.replace(emoji, '')
    rest = re.sub(r'^\s*(—|–|-|:|,)\s*', '', rest).strip()
    if rest[:1].islower():
        rest = rest[0].upper() + rest[1:]
    tag_html = ''.join(f'<span class="tag">{esc(t)}</span>' for t in tags[:3])
    return (f'<li class="card"><div class="card-top"><span class="owner">{esc(owner)}</span>'
            f'<span class="tags">{tag_html}</span></div><h3><a href="{href}">{title}</a></h3>'
            f'<p>{rest}</p>{ARROW}</li>')


def cards(rendered):
    def convert(match):
        items = re.findall(r'<li>(.*?)</li>', match.group(1), flags=re.S)
        if len(items) < 2 or not all(re.match(r'\s*(<p>)?\s*<a href=', i) for i in items):
            return match.group(0)
        converted = [card(i) for i in items]
        if any(c is None for c in converted):
            return match.group(0)
        return '<ul class="cards">' + ''.join(converted) + '</ul>'
    return re.sub(r'<ul>(.*?)</ul>', convert, rendered, flags=re.S)


def moment_table(rendered):
    """Turn the first 'I want / You want' table into the picks list that lights up on scroll."""
    match = re.search(r'<table>.*?</table>', rendered, flags=re.S)
    if not match:
        return rendered, False
    table = match.group(0)
    headers = [plain(h) for h in re.findall(r'<th[^>]*>(.*?)</th>', table, flags=re.S)]
    if not headers or not re.match(r'(I|You) want', headers[0]):
        return rendered, False
    rows = []
    for row in re.findall(r'<tr>(.*?)</tr>', table, flags=re.S)[1:]:
        cells = re.findall(r'<td[^>]*>(.*?)</td>', row, flags=re.S)
        if not cells:
            continue
        extra = f'<br><span class="o">{cells[2].strip()}</span>' if len(cells) > 2 else ''
        rows.append(f'<li><span class="task">{cells[0].strip()}</span><span class="pick">{cells[1].strip()}{extra}</span></li>')
    return rendered[:match.start()] + '<ol class="picks">' + ''.join(rows) + '</ol>' + rendered[match.end():], True


def entries(rendered):
    """Wrap each h3 block in the main skills section into an entry row."""
    parts = re.split(r'(?=<h[23][ >])', rendered)
    out, n = [], 0
    for part in parts:
        if part.startswith('<h3') and not part.startswith('<h3 class'):
            n += 1
            head_end = part.index('</h3>') + 5
            head = part[:head_end].replace('<h3', f'<h3 data-n="{n:02d}"', 1)
            out.append(f'<article class="entry">{head}<div class="entry-body">{part[head_end:]}</div></article>')
        else:
            out.append(part)
    return ''.join(out)


def faq_block(rendered):
    match = re.search(r'(<h2 id="faq">.*?</h2>)(.*?)(?=<h2 |\Z)', rendered, flags=re.S)
    if not match:
        return rendered
    qas = re.findall(r'<p><strong>(.*?)</strong>\s*(?:<br\s*/?>)?\s*(.*?)</p>', match.group(2), flags=re.S)
    if not qas:
        return rendered
    tail = re.sub(r'<p><strong>.*?</p>', '', match.group(2), flags=re.S)
    block = '<div class="faq">' + ''.join(f'<div class="qa"><h3>{q}</h3><p>{a.strip()}</p></div>' for q, a in qas) + '</div>'
    return rendered[:match.start()] + match.group(1) + block + tail + rendered[match.end():]


def statement_html(text):
    words = ''.join(f'<span class="w">{esc(w)}</span> ' for w in text.split())
    return f'<p class="statement">{words.strip()}</p>'


def prepare_markdown(markdown_text):
    body = markdown_text.split('\n', 1)[1]
    body = re.sub(r'^\s*>[^\n]*\n(>[^\n]*\n)*', '', body, count=1)          # lead quote under the title
    body = re.sub(r'(?m)^_Part of .*$', '', body)                            # repository footer
    body = re.sub(r'(?m)^---\s*$', '', body)
    body = re.sub(r'(?m)^Legend:.*$', '', body)
    return body


def transform(rendered, source, settings):
    toc = []

    def heading(match):
        level, content = match.group(1), match.group(3)
        identifier = github_slug(content)
        if level == '2':
            toc.append((identifier, plain(content)))
        return f'<h{level} id="{identifier}">{content}</h{level}>'

    rendered = re.sub(r'<h([23])([^>]*)>(.*?)</h\1>', heading, rendered, flags=re.S)
    rendered = re.sub(r'<a [^>]*class="anchor"[^>]*>.*?</a>', '', rendered, flags=re.S)
    rendered = re.sub(r'href="([^"]+)"', lambda m: 'href="' + esc(resolve(html.unescape(m.group(1)), source)) + '"', rendered)
    rendered, has_moment = moment_table(rendered)
    if settings.get('entries'):
        rendered = entries(rendered)
    rendered = cards(rendered)
    rendered = faq_block(rendered)
    rendered = re.sub(r'<pre><code[^>]*>(.*?)</code></pre>',
                      lambda m: f'<div class="code"><button class="copy" type="button">Copy</button><pre><code>{m.group(1)}</code></pre></div>',
                      rendered, flags=re.S)
    rendered = re.sub(r'<table>.*?</table>', lambda m: f'<div class="table">{m.group(0)}</div>', rendered, flags=re.S)
    if settings.get('statement') and not has_moment:
        first_h2 = rendered.find('<h2')
        rendered = rendered[:first_h2] + statement_html(settings['statement']) + rendered[first_h2:]
    rendered = re.sub(r'<p>\s*</p>', '', rendered)
    return rendered.strip(), toc


# ---------- page ----------

TEMPLATE = Template('''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title | Awesome Solo AI</title>
<meta name="description" content="$description">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="Yerdaulet Damir">
<meta name="theme-color" content="#080b0a">
<meta name="source-sha256" content="$digest">
<link rel="canonical" href="$canonical">
<link rel="alternate" type="text/markdown" href="$raw" title="Read as Markdown">
<link rel="alternate" type="text/plain" href="../llms.txt" title="Machine-readable catalog">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&amp;family=Space+Grotesk:wght@400;500;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="../topic.css?v=$version">
<script src="../topic.js?v=$version" defer></script>
<meta property="og:type" content="article">
<meta property="og:title" content="$title">
<meta property="og:description" content="$description">
<meta property="og:url" content="$canonical">
<meta property="og:image" content="${site}og.png">
<meta property="og:site_name" content="Awesome Solo AI">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="$title">
<meta name="twitter:description" content="$description">
<meta name="twitter:image" content="${site}og.png">
$schemas
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="nav"><div class="wrap">
  <a class="mark" href="../"><i></i>awesome-solo-ai</a>
  <nav aria-label="Topics">$nav</nav>
  <a class="nav-gh" href="$repository">GitHub</a>
</div></header>

<section class="hero" aria-labelledby="page-title">
  <div class="wrap">
    <div>
      <p class="crumb"><a href="../">Home</a> <span>/</span> $label</p>
      <h1 id="page-title">$h1</h1>
      <p class="lead">$lead</p>
      <div class="facts">
        <div><b>$repo_count</b><span>repositories</span></div>
        <div><b>$section_count</b><span>sections</span></div>
        <div><b>$checked</b><span>last checked</span></div>
      </div>
      <div class="actions">
        <a class="btn btn--solid" href="#$first">Browse the list $btn_arrow</a>
        <a class="btn btn--line" href="$raw">Read as Markdown</a>
      </div>
    </div>
    <div class="term" data-term>
      <div class="term-bar"><i></i><i></i><i></i><em>npx skills · one command, any agent</em></div>
      <div class="agents" role="tablist" aria-label="Coding agent"><span class="ind" aria-hidden="true"></span>$agent_tabs</div>
      <div class="term-body"><span class="cmd"><span class="p">$$</span> npx skills add $repo \\
    -a <span class="a" data-agent>claude-code</span></span>
<span class="o">✓ installed to</span> <span data-path>.claude/skills/</span></div>
      <div class="term-foot"><span>Pick your agent above.</span><button class="copy" type="button">Copy</button></div>
    </div>
  </div>
</section>

<div class="wrap layout">
  <aside class="toc" aria-label="On this page"><p>On this page</p><ol><span class="fill" aria-hidden="true"></span>$toc</ol></aside>
  <main id="content" class="prose">$body</main>
</div>

<section class="close" aria-labelledby="close-title">
  <div class="wrap">
    <h2 id="close-title">Missing a skill you use? <span>Add it in one pull request.</span></h2>
    <p>Send a skill, a correction or a tested example. Every entry needs a working use, its source and its limits.</p>
    <div class="actions"><a class="btn btn--solid" href="$contribute">Add a skill $btn_arrow</a><a class="btn btn--line" href="../llms.txt">Read llms.txt</a></div>
  </div>
</section>
<section class="more" aria-label="More topics">
  <div class="wrap"><p class="k">Keep reading</p><ul>$related</ul></div>
</section>
<footer><div class="wrap">
  <span>awesome-solo-ai · MIT · curated by Yerdaulet Damir</span>
  <nav aria-label="Footer"><a href="$repository">GitHub</a><a href="../llms.txt">llms.txt</a><a href="$contribute">Contribute</a><a href="$source">Edit this page</a></nav>
</div></footer>
</body>
</html>
''')


def build(source):
    settings = PAGES[source]
    slug = settings['slug']
    markdown_text = (ROOT / source).read_text()
    title = markdown_text.splitlines()[0].removeprefix('# ').strip()
    body, toc = transform(render(prepare_markdown(markdown_text)), source, settings)
    canonical = f'{SITE}{slug}/'
    updated = re.search(r'(?:Updated|rechecked on|Checked against each repository on|Checked on) (\d{1,2} [A-Z][a-z]+ \d{4}|\d{4}-\d{2}-\d{2})', markdown_text)
    modified = None
    if updated:
        value = updated.group(1)
        modified = value if '-' in value else datetime.strptime(value, '%d %B %Y').date().isoformat()
    article = {'@context': 'https://schema.org', '@type': 'Article', 'headline': title, 'description': settings['description'],
               'url': canonical, 'mainEntityOfPage': canonical, 'inLanguage': 'en', 'author': AUTHOR,
               'publisher': AUTHOR, 'image': f'{SITE}og.png',
               'isPartOf': {'@type': 'WebSite', 'name': 'Awesome Solo AI', 'url': SITE}}
    if modified:
        article['dateModified'] = modified
    schemas = [article,
               {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                   {'@type': 'ListItem', 'position': 1, 'name': 'Awesome Solo AI', 'item': SITE},
                   {'@type': 'ListItem', 'position': 2, 'name': settings['label'], 'item': canonical}]}]
    faq = faq_entries(markdown_text)
    if faq:
        schemas.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq})
    repos = repositories(markdown_text)
    if repos:
        schemas.append({'@context': 'https://schema.org', '@type': 'ItemList', 'name': title,
                        'numberOfItems': len(repos), 'itemListElement': repos})
    schema_html = '\n'.join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False).replace('<', '\\u003c') + '</script>' for s in schemas)

    nav = ''.join(f'<a href="../{p["slug"]}/"' + (' aria-current="page"' if src == source else '') + f'>{esc(p["nav"])}</a>'
                  for src, p in PAGES.items()) + '<a href="../frontend-design/">Frontend</a>'
    h1 = ''.join(f'<span class="l{" l--quiet" if quiet else ""}"><span>{esc(text)}</span></span>' for text, quiet in settings['h1'])
    tabs = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" data-id="{aid}" data-path="{path}">{esc(name)}</button>'
                   for i, (name, aid, path) in enumerate(AGENTS))
    toc_html = ''.join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
    related = ''.join(
        f'<li class="card"><div class="card-top"><span class="owner">awesome-solo-ai</span></div>'
        f'<h3><a href="../{p["slug"]}/">{esc(p["label"])}</a></h3><p>{esc(p["lead"].split(". ")[0].rstrip("."))}.</p>{ARROW}</li>'
        for src, p in PAGES.items() if src != source)
    related += ('<li class="card"><div class="card-top"><span class="owner">awesome-solo-ai</span></div>'
                '<h3><a href="../frontend-design/">Frontend without AI slop</a></h3>'
                f'<p>Design references, component libraries, GSAP and Motion, chosen by what you build.</p>{ARROW}</li>')
    checked = datetime.strptime(modified, '%Y-%m-%d').strftime('%-d %b') if modified else date.today().strftime('%-d %b')
    sections = len([t for i, t in toc if i != 'faq'])
    output = TEMPLATE.substitute(
        title=esc(title), description=esc(settings['description']), label=esc(settings['label']),
        canonical=canonical, digest=digest_for(source), schemas=schema_html, site=SITE, version=asset_version(),
        raw=f'https://raw.githubusercontent.com/yerdaulet-damir/awesome-solo-ai/main/{source}',
        repository=REPOSITORY, contribute=CONTRIBUTE, source=f'{REPOSITORY}/blob/main/{source}',
        nav=nav, h1=h1, lead=esc(settings['lead']), repo_count=len(repos), section_count=sections, checked=checked,
        first=toc[0][0] if toc else 'content', btn_arrow=BTN_ARROW, agent_tabs=tabs, repo=esc(settings['repo']),
        toc=toc_html, body=body, related=related)
    return ROOT / 'docs' / slug / 'index.html', output, modified


def update_sitemap(modified_by_slug):
    sitemap = ROOT / 'docs/sitemap.xml'
    text = sitemap.read_text()
    for slug, modified in modified_by_slug.items():
        loc = f'{SITE}{slug}/'
        entry = (f'  <url>\n    <loc>{loc}</loc>\n    <lastmod>{modified}</lastmod>\n'
                 f'    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n  </url>\n')
        pattern = re.compile(r'  <url>\n    <loc>' + re.escape(loc) + r'</loc>.*?</url>\n', re.S)
        text = pattern.sub(entry, text) if pattern.search(text) else text.replace('</urlset>', entry + '</urlset>')
    sitemap.write_text(text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.check:
        stale = [src for src, p in PAGES.items()
                 if not (ROOT / 'docs' / p['slug'] / 'index.html').exists()
                 or f'content="{digest_for(src)}"' not in (ROOT / 'docs' / p['slug'] / 'index.html').read_text()]
        if stale:
            raise SystemExit('Stale topic pages: ' + ', '.join(stale) + '. Run python3 scripts/build-topic-pages.py.')
        print('Topic pages match their sources.')
        return
    modified_by_slug = {}
    for source, settings in PAGES.items():
        path, output, modified = build(source)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(output)
        modified_by_slug[settings['slug']] = modified or date.today().isoformat()
        print(f'Built {path.relative_to(ROOT)}')
    update_sitemap(modified_by_slug)
    print('Updated docs/sitemap.xml.')


if __name__ == '__main__':
    main()
