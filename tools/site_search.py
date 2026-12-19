#!/usr/bin/env python3
"""
site_search.py: the site-wide search index (founder decision, December 19, 2026; page /search/, script /search.js).

After the site is built, this reads the English pages that search engines may index and writes /search-index.json:
one small record per page (address, title, description, kind, extra words from its headings), plus one record per
glossary term so a search can land on the definition itself. The page /search/ loads that file only when someone opens
it and searches in the browser, so nothing is sent anywhere and the rest of the site needs no JavaScript.

What is left out on purpose: pages marked noindex (old versions, review rounds, thank-you page), the research materials
subpages (protocols, reviews, data guides), short links, redirects and every translated page. Translated pages are reached
through the language links; this first version searches the English site only.

  python3 tools/site_search.py dist          write dist/search-index.json (build.py does this)
  python3 tools/site_search.py check dist    verify the written index
"""
import hashlib, html, json, os, re, sys

LANGS = ('es', 'pt', 'zh', 'ja', 'ko', 'tr', 'vi', 'hi', 'id', 'de')
KIND_ORDER = ('Study', 'Guide', 'Methods note', 'Definition', 'Chart', 'Page')
MAX_WORDS = 500  # characters of heading words kept per page


def strip(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()


def include(rel):
    """True for the page paths worth finding: top-level pages, a study's own page, the methods overview and measures page, methods notes, chart pages."""
    parts = rel.strip('/').split('/') if rel.strip('/') else []
    if not parts: return True
    if parts[0] in LANGS or parts[0] in ('s', 'RePEc', 'research-index.json'): return False
    if len(parts) == 1: return True
    if parts[0] == 'research': return len(parts) == 2 and parts[1] not in ('extraction',)
    if parts[0] == 'methods': return len(parts) == 2 or (len(parts) == 3 and parts[1] == 'notes')
    if parts[0] == 'charts': return len(parts) == 2
    return False


def kind_of(path, doc):
    """Chart, Study, Guide, Methods note or Page, from the address (a study's own page, a chart page) and the type badge."""
    parts = path.strip('/').split('/')
    if parts[0] == 'charts' and len(parts) == 2: return 'Chart'
    if parts[0] == 'research' and len(parts) == 2 and parts[1] != 'open-questions': return 'Study'
    if parts[0] == 'methods' and len(parts) == 3:
        m = re.search(r'class="badge b-([a-z-]+)"', doc)
        return 'Guide' if m and m.group(1) == 'guide' else 'Methods note'
    return 'Page'


def page_record(rel, doc):
    head = doc.split('</head>')[0]
    if 'content="noindex"' in head: return None
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', doc, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', head)
    if not h1 or not desc: return None
    main = doc.split('<main', 1)[-1].split('</main>')[0]
    words = ' '.join(strip(h) for h in re.findall(r'<h[23][^>]*>(.*?)</h[23]>', main, re.S))
    lede = re.search(r'<p class="lede"[^>]*>(.*?)</p>', main, re.S)
    if lede: words = strip(lede.group(1)) + ' ' + words
    url = '/' + rel[:-len('index.html')] if rel.endswith('index.html') else '/' + rel
    return {'u': url, 't': strip(h1.group(1)), 'd': html.unescape(desc.group(1)).strip(), 'k': kind_of(url, doc),
            'w': words[:MAX_WORDS]}


def glossary_records(doc):
    out = []
    for m in re.finditer(r'<section class="term" id="([^"]+)".*?<h2>(.*?)<a class="perm".*?<p class="plain">(.*?)</p>', doc, re.S):
        out.append({'u': f'/glossary/#{m.group(1)}', 't': strip(m.group(2)), 'd': strip(m.group(3)), 'k': 'Definition', 'w': ''})
    return out


def build(dist):
    recs = []
    for d, _, fs in os.walk(dist):
        for f in fs:
            if f != 'index.html': continue
            path = os.path.join(d, f)
            rel = os.path.relpath(path, dist).replace(os.sep, '/')
            if not include(rel[:-len('index.html')]): continue
            doc = open(path, encoding='utf-8').read()
            if '<html lang="en' not in doc[:200]: continue
            r = page_record(rel, doc)
            if not r or r['u'] == '/search/': continue
            recs.append(r)
            if r['u'] == '/glossary/': recs += glossary_records(doc)
    recs.sort(key=lambda r: (KIND_ORDER.index(r['k']), r['t'].lower(), r['u']))
    with open(os.path.join(dist, 'search-index.json'), 'w', encoding='utf-8') as fh:
        json.dump({'v': 1, 'items': recs}, fh, ensure_ascii=False, separators=(',', ':'))
    # The script is cached by browsers for minutes (GitHub Pages), so its address changes whenever the script does.
    page, js = os.path.join(dist, 'search', 'index.html'), os.path.join(dist, 'search.js')
    if os.path.isfile(page) and os.path.isfile(js):
        v = hashlib.sha256(open(js, 'rb').read()).hexdigest()[:10]
        doc = open(page, encoding='utf-8').read()
        open(page, 'w', encoding='utf-8').write(doc.replace('src="/search.js"', f'src="/search.js?v={v}"'))
    return len(recs)


def check(dist):
    errs = []
    p = os.path.join(dist, 'search-index.json')
    if not os.path.isfile(p): return ['missing search-index.json']
    items = json.load(open(p, encoding='utf-8')).get('items', [])
    if not items: errs.append('search-index.json is empty')
    seen = set()
    for r in items:
        if not all(r.get(k) for k in ('u', 't', 'd', 'k')):
            errs.append(f'search record incomplete: {r.get("u")}'); continue
        if r['u'] in seen: errs.append(f'search record twice: {r["u"]}')
        seen.add(r['u'])
        base = r['u'].split('#')[0]
        t = os.path.join(dist, base.strip('/'))
        if not (os.path.isfile(t) or os.path.isfile(os.path.join(t, 'index.html'))): errs.append(f'search record points nowhere: {r["u"]}')
    return errs


def main(argv):
    if argv[1:2] == ['check'] and len(argv) == 3:
        errs = check(argv[2])
        for e in errs: print('ERROR:', e)
        return 1 if errs else 0
    if len(argv) == 2:
        print(f'search-index.json: {build(argv[1])} records'); return 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
