#!/usr/bin/env python3
"""
indexnow.py: tells search engines that use IndexNow (Bing, which also feeds DuckDuckGo and Ecosia, plus Yandex,
Seznam, Naver and others) which pages changed, so they recrawl within hours instead of weeks. Google does not use
IndexNow; it reads sitemap.xml, submitted once in Search Console (RUNBOOK.md, "Search engines").

  INDEXNOW_ALL=true ... changed        lists every page instead (a manual full resubmission)
  python3 tools/indexnow.py changed     after build.py: prints the URLs in dist/sitemap.xml whose page differs from
                                        the live site (new or edited), as one JSON list
  python3 tools/indexnow.py ping URLS   after deploy: submits that JSON list to IndexNow

The key is public by design: IndexNow checks that https://<domain>/<key>.txt holds it, which proves we own the site.
It lives in site.json as indexnow_key; build.py writes the key file. Standard library only.
"""
import json, os, re, sys, urllib.error, urllib.request

log = lambda m: print(m, file=sys.stderr)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
S = json.load(open(os.path.join(ROOT, 'site.json')))
UA = {'User-Agent': 'theeconomicnode-indexnow/1'}


def local_file(url):
    path = url[len(S['base_url']):].strip('/')
    f = os.path.join(DIST, path)
    return os.path.join(f, 'index.html') if os.path.isdir(f) or not path else f


def live(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        log(f'{url}: HTTP {e.code}')
        return b'<unreadable>'
    except Exception as e:
        log(f'{url}: {type(e).__name__}: {e}')
        return b'<unreadable>'


def changed(everything=False):
    urls = re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(DIST, 'sitemap.xml')).read())
    if everything:
        return [u for u in urls if os.path.isfile(local_file(u))]
    out = []
    for u in urls:
        f = local_file(u)
        if not os.path.isfile(f):
            continue
        now = live(u)
        if now == b'<unreadable>':
            continue  # cannot tell; skip rather than resubmit everything when the site is down
        if now is None or now != open(f, 'rb').read():
            out.append(u)
            log(f'{u}: new or changed')
        else:
            log(f'{u}: unchanged')
    return out


def ping(urls):
    key = S.get('indexnow_key')
    if not key or not urls:
        print('IndexNow: nothing to submit' if key else 'IndexNow: no indexnow_key in site.json; skipped')
        return True
    body = json.dumps({'host': S['domain'], 'key': key, 'keyLocation': f'{S["base_url"]}/{key}.txt',
                       'urlList': urls[:10000]}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, method='POST',
                                 headers={**UA, 'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f'IndexNow: HTTP {r.status}; submitted {len(urls)} URL(s):\n  ' + '\n  '.join(urls))
            return True
    except urllib.error.HTTPError as e:
        # 422/403 usually mean the key file is not live yet (first deploy); the next deploy resubmits.
        print(f'IndexNow: HTTP {e.code} {e.read()[:300]!r}')
        return e.code in (403, 422, 429)


if __name__ == '__main__':
    if sys.argv[1:2] == ['changed']:
        print(json.dumps(changed(everything=os.environ.get('INDEXNOW_ALL') == 'true')))
    elif sys.argv[1:2] == ['ping']:
        sys.exit(0 if ping(json.loads(sys.argv[2] if len(sys.argv) > 2 else '[]')) else 1)
    else:
        sys.exit(__doc__)
