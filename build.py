#!/usr/bin/env python3
"""
build.py: builds The Economic Node website into dist/ (plain HTML, no dependencies, no JavaScript needed to read).

  python3 build.py            build dist/
  python3 build.py --check    build, then verify internal links and required files

Inputs: site.json (settings), content/*.html (page bodies with a JSON header comment), studies.json (public register),
studies/<slug>/ (a study's page and files, copied only when the study is published), static/ (CSS, preview images).
A page header may set image, image_alt, image_width, image_height and og_type to override the site's preview card.
"""
import datetime as dt, hashlib, html, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
S = json.load(open(os.path.join(ROOT, 'site.json')))
REG = json.load(open(os.path.join(ROOT, 'studies.json')))
NAV = [('Research', '/research/', 'research'), ('Methods', '/methods/', 'methods'), ('About', '/about/', 'about'), ('Contact', '/contact/', 'contact')]
# Footer columns: (heading, [(label, href)]). Social accounts and the feed are appended to Connect from site.json.
FOOTER = [('Research', [('Research register', '/research/'), ('Methods', '/methods/'), ('Challenge our research', '/challenge/')]),
          ('About', [('About', '/about/'), ('Independence', '/independence/'), ('Licence', '/licence/'), ('Privacy', '/privacy/'), ('Terms', '/terms/')]),
          ('Connect', [('Contact', '/contact/'), ('Subscribe', '/subscribe/'), ('RSS feed', '/feed.xml')])]
# Cache-busting: browsers keep /style.css for up to 10 minutes (GitHub Pages), so a new page could be shown with the
# old stylesheet. The query changes whenever the stylesheet does.
CSS_V = hashlib.sha256(open(os.path.join(ROOT, 'static', 'style.css'), 'rb').read()).hexdigest()[:10]
FONTS = ('/fonts/source-serif-4-latin-wght-normal.woff2', '/fonts/inter-latin-wght-normal.woff2')

# The three publication types. Every page, feed entry, card and post uses these names and badges, so a methods
# explanation is never mistaken for an empirical finding. The research register lists all three.
CATS = {
    'study': ('Study', 'Original empirical findings, tested against a frozen, timestamped protocol.'),
    'research-note': ('Research note', 'Short empirical observations, narrower than a study, labelled as notes and reviewed before publication.'),
    'methods-note': ('Methods note', 'How the research is done: tools, procedures and their limits. Not findings.'),
}

def badge(kind):
    return f'<span class="badge b-{kind}">{CATS[kind][0]}</span>'

NOTES = []  # methods notes (content pages with "kind": "methods-note"), newest first; filled by build()

def long_date(iso):
    d = dt.date.fromisoformat(iso); return f'{d:%B} {d.day}, {d.year}'

def subs(text):
    if S['contact_email'] and S['repo_url']:
        how = (f'Open an issue on our <a href="{S["repo_url"]}/issues/new/choose">GitHub repository</a> using the "Challenge" template, '
               f'or email <a href="mailto:{S["contact_email"]}">{S["contact_email"]}</a>.')
    elif S['repo_url']:
        how = f'Open an issue on our <a href="{S["repo_url"]}/issues/new/choose">GitHub repository</a> using the "Challenge" template.'
    else:
        how = 'Submission details will be posted here when the first study is published.'
    gc = S.get('goatcounter')
    stats = (f' We count visits with <a href="https://www.goatcounter.com/">GoatCounter</a>, which uses no cookies and stores '
             f'no personal data, to learn which pages and links bring readers. <a href="https://{gc}.goatcounter.com/">The counts are public</a>.') if gc else ''
    email = S['contact_email']
    contact = (f'<p class="email"><a href="mailto:{email}">{email}</a></p>' if email
               else '<div class="note">Our contact address will be listed here shortly.</div>')
    return (text.replace('{{analytics_note}}', stats)
                .replace('{{contact_email}}', contact)
                .replace('{{methods_notes}}', notes_list())
                .replace('{{subscribe_form}}', subscribe_form())
                .replace('{{follow_list}}', follow_list())
                .replace('{{disclosure_date_long}}', long_date(S['disclosure_date']))
                .replace('{{licence_text}}', html.escape(S['licence_text']))
                .replace('{{challenge_how}}', how))

def page(meta, body):
    url = S['base_url'] + meta['path'].replace('index.html', '')
    nav = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if meta.get("nav") == k else ""}>{t}</a>' for t, h, k in NAV)
    title = meta['title'] if meta['path'] == '/' else f'{meta["title"]} | {S["name"]}'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': S['base_url'] + '/#org', 'name': S['name'], 'url': S['base_url'] + '/', 'description': S['tagline']},
        {'@type': 'WebPage', 'url': url, 'name': meta['title'], 'description': meta['description'], 'publisher': {'@id': S['base_url'] + '/#org'}}]}
    # max-image-preview:large lets Google Discover and News show the large preview image, which they require.
    robots = ('<meta name="robots" content="noindex">' if meta.get('noindex')
              else '<meta name="robots" content="max-image-preview:large">')
    img = S['base_url'] + meta.get('image', S['og_image'])
    img_alt = html.escape(meta.get('image_alt', S['og_image_alt']))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(meta['description'])}">
<link rel="canonical" href="{url}">{robots}
<meta property="og:title" content="{html.escape(meta['title'])}">
<meta property="og:description" content="{html.escape(meta['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{S['name']}">
<meta property="og:type" content="{meta.get('og_type', 'website')}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="{meta.get('image_width', 1200)}">
<meta property="og:image:height" content="{meta.get('image_height', 630)}">
<meta property="og:image:alt" content="{img_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(meta['title'])}">
<meta name="twitter:description" content="{html.escape(meta['description'])}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{img_alt}">
{''.join(f'<link rel="preload" href="{f}" as="font" type="font/woff2" crossorigin>' for f in FONTS)}
<link rel="stylesheet" href="/style.css?v={CSS_V}">
<link rel="alternate" type="application/atom+xml" title="{S['name']}: new research" href="/feed.xml">{analytics()}
<script type="application/ld+json">{json.dumps(ld, separators=(',', ':'))}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="in"><a class="brand" href="/">The Economic <span>Node</span></a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''

def footer():
    """Quiet footer: identity, three link groups, then disclosure and licence on a restrained bottom line."""
    soc = S.get('social') or {}
    social = [f'<a rel="me" href="{html.escape(u.format(soc[k]))}">{t}</a>' for k, t, u in SOCIAL if soc.get(k)]
    cols = []
    for head, links in FOOTER:
        items = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in links)
        if head == 'Connect' and social:
            items += f'<li class="social">{" · ".join(social)}</li>'
        cols.append(f'<div><p class="fh">{head}</p><ul>{items}</ul></div>')
    return f'''<footer><div class="in">
<div class="fid"><a class="brand" href="/">The Economic <span>Node</span></a><p>{S['tagline']}.</p></div>
<nav class="fcols" aria-label="Site">{"".join(cols)}</nav>
<div class="flegal"><p>Not financial advice. Disclosure: the founder holds bitcoin. <a href="/about/#disclosure">Details</a></p>
<p>© {dt.date.today().year} {S['name']}. {html.escape(S['licence_text'])} <a href="/licence/">Licence details</a></p></div>
</div></footer>'''

SOCIAL = [('bluesky', 'Bluesky', 'https://bsky.app/profile/{}'), ('mastodon', 'Mastodon', '{}'),
          ('nostr_npub', 'Nostr', 'https://njump.me/{}'), ('x', 'X', 'https://x.com/{}'),
          ('youtube', 'YouTube', 'https://www.youtube.com/@{}')]

def subscribe_form():
    """Email signup. Buttondown (free up to 100 subscribers, sends from our domain); plain HTML form, no script."""
    user = (S.get('newsletter') or {}).get('buttondown_username')
    if not user:
        return ('<div class="note">Email updates open soon. Until then, follow new research with the '
                '<a href="/feed.xml">RSS feed</a>.</div>')
    return (f'<form class="subscribe" action="https://buttondown.com/api/emails/embed-subscribe/{html.escape(user)}" method="post">'
            '<label for="sub-email">Email address</label> '
            '<input type="email" name="email" id="sub-email" required autocomplete="email"> '
            '<button type="submit">Subscribe</button></form>'
            '<p class="muted">One email when a study, research note or correction is published. No ads, '
            'unsubscribe in one click. Sent by Buttondown on our behalf; we never share or sell addresses.</p>')

def follow_list():
    soc = S.get('social') or {}
    items = [f'<li><a rel="me" href="{html.escape(u.format(soc[k]))}">{t}</a></li>' for k, t, u in SOCIAL if soc.get(k)]
    return f'<ul>{"".join(items)}</ul>' if items else '<p>Our accounts will be listed here once they are live.</p>'

def notes_list():
    """Methods notes explain how we work. A separate category: not research, not counted with studies."""
    if not NOTES:
        return '<p>None yet.</p>'
    return '<ul class="pubs">' + ''.join(pub_item('methods-note', m['path'], m['title'], m['date'], m['description']) for m in NOTES) + '</ul>'

def pub_item(kind, href, title, date, summary):
    return (f'<li>{badge(kind)} <span class="muted">{long_date(date)}</span><br><a class="pt" href="{href}">{html.escape(title)}</a>'
            f'<br><small>{html.escape(summary)}</small></li>')

def note_banner(meta):
    return (f'<p class="kicker">{badge("methods-note")} <span class="muted">{long_date(meta["date"])}</span>'
            f' <a href="/research/#methods-notes">Listed in the research register</a></p>\n')

def nostr_json():
    """NIP-05: makes _@theeconomicnode.com (shown as theeconomicnode.com) a verified name for our Nostr key."""
    npub = (S.get('social') or {}).get('nostr_npub')
    if not npub: return None
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))
    from platforms import bech32_decode
    return json.dumps({'names': {'_': bech32_decode(npub, 'npub').hex()}}) + '\n'

def analytics():
    gc = S.get('goatcounter')
    return f'\n<script data-goatcounter="https://{gc}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>' if gc else ''

def feed():
    """Atom feed of published studies and corrections: for feed readers, a newsletter service and aggregators."""
    e = html.escape
    items = [(s['date'], f'{S["base_url"]}/research/{s["slug"]}/', s['title'], s.get('summary') or '', kind_of(s))
             for s in REG['studies'] if s.get('published') and s.get('date')]
    items += [(m['date'], S['base_url'] + m['path'], m['title'], m['description'], 'methods-note') for m in NOTES]
    items = [(d, u, u, f'{CATS[k][0]}: {t}', sm, k) for d, u, t, sm, k in items]
    items += [(c['date'], f'{S["base_url"]}/research/', f'tag:{S["domain"]},{c["date"]}:correction-{i}',
               f'Correction: {c["text"][:80]}', c['text'], 'correction') for i, c in enumerate(REG['corrections']) if c.get('date')]
    items.sort(reverse=True)
    updated = (items[0][0] if items else S['disclosure_date']) + 'T00:00:00Z'
    entries = ''.join(f'<entry><title>{e(t)}</title><link href="{u}"/><id>{i}</id><updated>{d}T00:00:00Z</updated>'
                      f'<category term="{k}" label="{e(CATS[k][0]) if k in CATS else "Correction"}"/>'
                      f'<summary>{e(sm)}</summary></entry>\n' for d, u, i, t, sm, k in items)
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            f'<title>{e(S["name"])}</title><subtitle>{e(S["tagline"])}</subtitle>'
            f'<link href="{S["base_url"]}/feed.xml" rel="self"/><link href="{S["base_url"]}/"/>'
            f'<id>{S["base_url"]}/</id><updated>{updated}</updated><author><name>{e(S["name"])}</name></author>'
            f'<rights>{e(S["licence_text"])}</rights>\n{entries}</feed>\n')

def kind_of(s):
    return s.get('kind') or 'study'

def register_body():
    """The authoritative index of everything we publish. Posts, videos, emails and methods notes link back here."""
    pub = [s for s in REG['studies'] if s.get('published')]
    out = ['<h1>Research register</h1>',
           '<p class="lede">The authoritative index of everything we publish, including null and narrower results, with each item\'s '
           'current version, corrections and any findings it replaced. Posts, videos and emails link back here or to the permanent page of a study.</p>',
           '<dl class="cats">' + ''.join(f'<div><dt>{badge(k)}</dt><dd>{html.escape(d)}</dd></div>' for k, (_, d) in CATS.items()) + '</dl>',
           '<h2 id="findings">Studies and research notes</h2>']
    if pub:
        rows = ''.join(f'<tr><td>{badge(kind_of(s))}<br><a class="pt" href="/research/{s["slug"]}/">{html.escape(s["title"])}</a><br><small>{html.escape(s.get("summary") or "")}</small></td>'
                       f'<td>{html.escape(s["territory"])}</td><td>{html.escape(s.get("finding_type") or "")}</td><td>v{s["version"]}, {s["date"]}</td></tr>' for s in pub)
        out.append(f'<table><thead><tr><th>Publication</th><th>Territory</th><th>Result</th><th>Version</th></tr></thead><tbody>{rows}</tbody></table>')
    else:
        out.append('<div class="note"><b>No studies published yet.</b> The first studies are going through their checks. '
                   'Each will appear here with its type, result (confirmed, narrower, null or inconclusive), version and permanent identifier.</div>')
    out.append('<h2 id="methods-notes">Methods notes</h2>'
               '<p>How we work. Methods notes explain our tools and procedures; they are not findings and are listed apart from them.</p>' + notes_list())
    out.append('<h2>What each study includes</h2><p>The standard every study and research note must meet before it is listed here.</p><ul class="includes">'
               '<li><b>The question and a short answer,</b> with the result type: confirmed, narrower, null or inconclusive.</li>'
               '<li><b>Version and permanent identifier.</b> Each version is dated and keeps its own address; earlier versions stay available.</li>'
               '<li><b>The method and its frozen protocol.</b> The tests and pass/fail rules, with a Bitcoin timestamp showing they were fixed before the confirming data was examined.</li>'
               '<li><b>What the evidence cannot tell us:</b> definitions, limitations and what a result does not show.</li>'
               '<li><b>Data and code.</b> Aggregate datasets and the code that rebuilds every chart and table.</li>'
               '<li><b>Reviews and responses.</b> Every review, unedited, and our answer to each point.</li>'
               '<li><b>Corrections,</b> dated, on the study and in the list below.</li></ul>')
    out.append('<h2 id="corrections">Corrections and revisions</h2>')
    if REG['corrections']:
        out.append('<ul>' + ''.join(f'<li>{html.escape(c["date"])}: {html.escape(c["text"])}</li>' for c in REG['corrections']) + '</ul>')
    else:
        out.append('<p>None yet. Every correction to a published finding will be listed here, dated, with what changed and why.</p>')
    out.append('<p>Research questions under investigation are not listed until their study is published. Their protocols are timestamped in advance, so the order of events can still be verified.</p>')
    return '\n'.join(out)

def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    os.makedirs(DIST)
    raws = []
    for d, _, fs in os.walk(os.path.join(ROOT, 'content')):
        for fn in sorted(fs):
            if not fn.endswith('.html'): continue
            raw = open(os.path.join(d, fn), encoding='utf-8').read()
            m = re.match(r'<!--(\{.*?\})-->\n', raw, re.S)
            raws.append((json.loads(m.group(1)), raw[m.end():]))
    NOTES[:] = sorted((m for m, _ in raws if m.get('kind') == 'methods-note'), key=lambda m: m['date'], reverse=True)
    pages = []
    for meta, body in sorted(raws, key=lambda r: r[0]['path']):
        if meta.get('kind') == 'methods-note':
            meta.setdefault('og_type', 'article'); body = note_banner(meta) + body
        pages.append((meta, subs(body)))
    pages.append(({'title': 'Research register', 'description': 'All published Economic Node studies with result types, versions, corrections and superseded findings.',
                   'path': '/research/', 'nav': 'research'}, register_body()))
    for s in REG['studies']:
        src = os.path.join(ROOT, 'studies', s['slug'])
        if s.get('published') and os.path.isdir(src):
            shutil.copytree(src, os.path.join(DIST, 'research', s['slug']))
    for meta, body in pages:
        p = meta['path']
        dest = os.path.join(DIST, p.strip('/'), 'index.html') if p.endswith('/') else os.path.join(DIST, p.strip('/'))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w', encoding='utf-8').write(page(meta, body))
    shutil.copytree(os.path.join(ROOT, 'static'), DIST, dirs_exist_ok=True)
    open(os.path.join(DIST, 'CNAME'), 'w').write(S['domain'] + '\n')
    open(os.path.join(DIST, '.nojekyll'), 'w').close()
    open(os.path.join(DIST, 'feed.xml'), 'w', encoding='utf-8').write(feed())
    if (nj := nostr_json()):
        os.makedirs(os.path.join(DIST, '.well-known'), exist_ok=True)
        open(os.path.join(DIST, '.well-known', 'nostr.json'), 'w').write(nj)
    if S.get('indexnow_key'):  # IndexNow ownership file (tools/indexnow.py); the key is public by design
        open(os.path.join(DIST, S['indexnow_key'] + '.txt'), 'w').write(S['indexnow_key'])
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {S["base_url"]}/sitemap.xml\n')
    urls = [S['base_url'] + m['path'] for m, _ in pages if not m.get('noindex')]
    urls += [f'{S["base_url"]}/research/{s["slug"]}/' for s in REG['studies'] if s.get('published')]
    today = dt.date.today().isoformat()
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in sorted(set(urls))) + '</urlset>\n')
    pub = [s for s in REG['studies'] if s.get('published')]
    llms = [f'# {S["name"]}', '', f'> {S["tagline"]}. Empirical Bitcoin economics: aggregate measurements from the public Bitcoin ledger, '
            'read from our own full node, published with the data and code to reproduce them. Not market signals, not investment advice.', '',
            'Three publication types: studies (original empirical findings), research notes (short, narrower empirical observations) and methods notes (how the research is done; not findings).', '',
            '## Key pages', f'- [Research register]({S["base_url"]}/research/): the authoritative index of everything published: studies, research notes and methods notes, with versions and corrections',
            f'- [How our methods work]({S["base_url"]}/methods/): pre-registered, timestamped protocols; reproducibility; reviews',
            f'- [About]({S["base_url"]}/about/): what we are and are not; disclosure',
            f'- [Independence policy]({S["base_url"]}/independence/)',
            f'- [Contact]({S["base_url"]}/contact/): research, collaboration and media enquiries', '', '## Studies']
    llms += [f'- {CATS[kind_of(s)][0]}: [{s["title"]}]({S["base_url"]}/research/{s["slug"]}/): {s.get("summary") or ""}' for s in pub] or ['- None published yet.']
    llms += ['', '## Methods notes', 'How we work: explanations of our tools and procedures. Not research findings, and listed apart from them in the research register.']
    llms += [f'- [{m["title"]}]({S["base_url"]}{m["path"]}): {m["description"]}' for m in NOTES] or ['- None published yet.']
    llms += ['', '## Citing', 'Cite the study title, version and DOI shown on each study page. Measurements are aggregates of transaction outputs; '
             'see each study for what they can and cannot show.', '',
             '## Licence', f'{S["licence_text"]} Reuse is welcome with attribution for text and charts. Details: {S["base_url"]}/licence/']
    open(os.path.join(DIST, 'llms.txt'), 'w').write('\n'.join(llms) + '\n')
    print(f'Built {len(pages)} pages and {len(pub)} published studies into dist/')

def check():
    bad, files = [], []
    for d, _, fs in os.walk(DIST):
        files += [os.path.join(d, f) for f in fs]
    for f in files:
        if not f.endswith('.html'): continue
        for href in re.findall(r'href="(/[^"#?]*)', open(f, encoding='utf-8').read()):
            t = os.path.join(DIST, href.strip('/'))
            if not (os.path.isfile(t) or os.path.isfile(os.path.join(t, 'index.html'))): bad.append(f'{os.path.relpath(f, DIST)} -> {href}')
    for need in ('index.html', '404.html', 'CNAME', 'robots.txt', 'sitemap.xml', 'feed.xml', 'llms.txt', 'style.css', S['og_image'].lstrip('/')):
        if not os.path.exists(os.path.join(DIST, need)): bad.append('missing ' + need)
    for f in files:
        if not f.endswith('.html'): continue
        for src in re.findall(r'<meta (?:property="og:image"|name="twitter:image") content="' + re.escape(S['base_url']) + r'(/[^"]+)"', open(f, encoding='utf-8').read()):
            if not os.path.isfile(os.path.join(DIST, src.strip('/'))): bad.append(f'{os.path.relpath(f, DIST)} -> preview image {src} missing')
    leaks = [f for f in files if re.search(r'/home/|osuser|research@(?!(mail\.)?' + re.escape(S['domain']) + r')|\.scanner_rpc|127\.0\.0\.1', open(f, encoding='utf-8', errors='ignore').read())]
    bad += ['private path in ' + os.path.relpath(f, DIST) for f in leaks]
    print('Check passed' if not bad else 'Check FAILED:\n  ' + '\n  '.join(bad))
    if S['pending']: print('Pending settings:\n  ' + '\n  '.join(S['pending']))
    return not bad

if __name__ == '__main__':
    build()
    if '--check' in sys.argv: sys.exit(0 if check() else 1)
