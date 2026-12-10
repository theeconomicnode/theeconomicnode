#!/usr/bin/env python3
"""
most_read.py: ranks published work by page views from GoatCounter's public counter, for the "Most read" list on the
research register (founder decision, December 10, 2026). Standard library only.

  python3 tools/most_read.py --out most-read.json      fetch counts and write the ranking (the deploy does this weekly)

For every published study, research note and methods note it asks https://<code>.goatcounter.com/counter/<path>.json,
GoatCounter's visitor counter (needs "Allow adding visitor counts on your website" ticked in GoatCounter's settings;
SETUP.md section 7, step 4). A page the counter doesn't know (404) counts as no data. Never fails the build: if GoatCounter
can't be reached, the file says so and the list stays hidden. build.py shows the list only with at least MIN_ITEMS
pages that have views, so a single publication never produces a list of one.
"""
import argparse, datetime as dt, json, os, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_ITEMS = 3
SHOW = 5


def pages(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    out = [{'path': f'/research/{s["slug"]}/', 'title': s['title'], 'kind': s.get('kind') or 'study'}
           for s in reg['studies'] if s.get('published') and s.get('slug')]
    d = os.path.join(root, 'content', 'methods-notes')
    for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if fn.endswith('.html'):
            head = open(os.path.join(d, fn), encoding='utf-8').read(4000)
            m = re.search(r'<!--\s*(\{.*?\})\s*-->', head, re.S)
            meta = json.loads(m.group(1)) if m else {}
            if meta.get('path') and meta.get('title') and not meta.get('draft'):
                out.append({'path': meta['path'], 'title': meta['title'], 'kind': 'methods-note'})
    return out


def fetch(code, path):
    url = f'https://{code}.goatcounter.com/counter/{urllib.parse.quote(path, safe="")}.json'
    req = urllib.request.Request(url, headers={'User-Agent': 'TheEconomicNode-most-read/1.0 (+https://theeconomicnode.com)'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return int(re.sub(r'\D', '', str(json.load(r).get('count', ''))) or 0)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return 0
        raise


def rank(items, counts):
    ranked = [{**it, 'views': counts[it['path']]} for it in items if counts.get(it['path'])]
    ranked.sort(key=lambda x: (-x['views'], x['title']))
    return ranked


def run(code, root=ROOT, get=fetch):
    items = pages(root)
    counts, error = {}, None
    try:
        for it in items:
            counts[it['path']] = get(code, it['path'])
    except Exception as e:
        error = f'{type(e).__name__}: {e}'
    return {'updated': dt.date.today().isoformat(), 'source': f'https://{code}.goatcounter.com/',
            'error': error, 'items': [] if error else rank(items, counts)}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    site = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
    res = run(site['goatcounter']) if site.get('goatcounter') else {'error': 'no goatcounter code in site.json', 'items': []}
    json.dump(res, open(a.out, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    print(f'{len(res["items"])} ranked' + (f'; {res["error"]}' if res.get('error') else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
