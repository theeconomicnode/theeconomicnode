#!/usr/bin/env python3
"""
link_audit.py: every link on the live site, inside and out. Read-only; standard library only.

  python3 tools/monitor/link_audit.py --out REPORT.md [--base https://theeconomicnode.com]

Covers what site_health.py does not:
  - every href/src on every sitemap page, internal AND external (social profiles, Spotify, licences, sources)
  - feed.xml, feed.json, the podcast feed (and each episode's audio), llms.txt, robots.txt, the catalogue and the
    static data endpoints (/data/index.json and every URL it lists), each of which must parse
  - hreflang: every alternate page answers 200 and links back
  - the HTTPS certificate: valid for the domain, days until it expires; http:// redirects to https://
External sites that refuse automated requests (403/429/999, common for X, LinkedIn-style sites) are listed as
"unverified", not as failures. Exits 1 on a broken internal link, feed, endpoint, hreflang or certificate problem,
or an external link that is gone (404/410) or does not resolve.
"""
import argparse, datetime as dt, json, os, re, socket, ssl, sys, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

UA = 'Mozilla/5.0 (compatible; TheEconomicNode-link-audit/1.0; +https://theeconomicnode.com)'
SKIP = ('mailto:', 'tel:', 'data:', 'javascript:', '#')
BOT_WALL = {401, 403, 405, 429, 451, 999}
NAMESPACE_URLS = ('http://purl.org/rss/1.0/modules/content/', 'http://www.itunes.com/dtds/podcast-1.0.dtd',
                  'http://www.w3.org/2005/Atom', 'http://www.sitemaps.org/schemas/sitemap/0.9',
                  'https://www.w3.org/2005/Atom', 'https://jsonfeed.org/version/1.1', 'https://schema.org',
                  'http://schema.org', 'https://podcastindex.org/namespace/1.0')


def fetch(url, method='GET', attempts=2):
    """Status, final URL and body. A connection-level error (no HTTP answer) is retried once after a pause, and
    its reason is kept (e.g. 'URLError: timed out', 'URLError: [SSL: ...]'), so a failure in the report says why."""
    req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, 'Accept': '*/*'})
    err = ''
    for i in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read(3_000_000) if method == 'GET' else b''
                return r.status, r.geturl(), body.decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            return e.code, url, ''
        except Exception as e:
            reason = getattr(e, 'reason', None) or e
            err = f'{type(e).__name__}: {reason}'[:160]
            if i + 1 < attempts:
                time.sleep(5)
    return 0, url, err


def probe(url):
    """Status of a link: HEAD first (cheap), GET when HEAD is refused or unsupported."""
    st, final, _ = fetch(url, 'HEAD')
    if st in (0, 400, 403, 404, 405, 429, 501):
        st2, final2, err = fetch(url, 'GET')
        if st2:
            return st2, final2, ''
        return st, final, err
    return st, final, ''


def links(html):
    out = set()
    # Example snippets shown as code (e.g. the embed note's shortened <a href="…">) are not links on the page.
    html = re.sub(r'<(pre|code)\b.*?</\1>', '', html, flags=re.S | re.I)
    for u in re.findall(r'(?:href|src)="([^"]+)"', html):
        u = u.replace('&amp;', '&').strip()
        if u and not u.startswith(SKIP):
            out.add(u)
    return out


def cert(host):
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((host, 443), timeout=20) as s, ctx.wrap_socket(s, server_hostname=host) as t:
            c = t.getpeercert()
        exp = dt.datetime.strptime(c['notAfter'], '%b %d %H:%M:%S %Y %Z')
        return None, (exp - dt.datetime.utcnow()).days
    except Exception as e:
        return f'{type(e).__name__}: {e}', None


def archive_pending(url, st, errname=''):
    """True for a web.archive.org link that is 404/410 or does not answer: the copy is not made yet or the archive is busy."""
    return urllib.parse.urlparse(url).hostname == 'web.archive.org' and (st in (404, 410) or st == 0)


def run(base):
    base = base.rstrip('/')
    host = urllib.parse.urlparse(base).hostname
    fails, warns, notes = [], [], []
    pages = {}

    err, days = cert(host)
    if err:
        fails.append(f'HTTPS certificate for {host}: {err}')
    else:
        (fails if days < 14 else notes).append(f'HTTPS certificate for {host} valid, expires in {days} days')
    for h in (host, 'www.' + host):
        st, final, _ = fetch(f'http://{h}/', 'GET')
        if st != 200 or not final.startswith(base):
            warns.append(f'http://{h}/ ends at {final} (HTTP {st}); expected {base}/')

    st, _, robots = fetch(base + '/robots.txt')
    if st != 200 or f'Sitemap: {base}/sitemap.xml' not in robots:
        fails.append('robots.txt missing or does not name the sitemap')
    st, _, sm = fetch(base + '/sitemap.xml')
    sitemap = re.findall(r'<loc>([^<]+)</loc>', sm) if st == 200 else []
    if not sitemap:
        fails.append(f'sitemap.xml: HTTP {st} or empty')

    for url in sitemap:
        st, _, html = fetch(url)
        if st != 200:
            fails.append(f'{url}: HTTP {st}')
            continue
        pages[url] = html

    # feeds and machine-readable endpoints: must load and parse
    targets = set()
    for path, kind in (('/feed.xml', 'xml'), ('/podcast/feed.xml', 'xml'), ('/feed.json', 'json'),
                       ('/research/catalogue.json', 'json'), ('/data/index.json', 'json'), ('/llms.txt', 'text')):
        st, _, body = fetch(base + path)
        if st != 200:
            fails.append(f'{path}: HTTP {st}')
            continue
        try:
            if kind == 'xml':
                ET.fromstring(body)
                targets |= {u.replace('&amp;', '&') for u in re.findall(r'(?:url|href)="(https?://[^"]+)"', body)}
                targets |= set(re.findall(r'<(?:link|loc|guid)>(https?://[^<]+)<', body))
            elif kind == 'json':
                d = json.loads(body)
                targets |= set(re.findall(r'"(https?://[^"\s]+)"', body))
                targets |= {base + u for u in re.findall(r'"(/[^"\s]+)"', body) if not u.startswith('//')}
            else:
                if not body.startswith('#'):
                    fails.append('llms.txt does not start with a heading')
                targets |= {u.rstrip('.,;:') for u in re.findall(r'https?://[^\s)>\]]+', body)
                            if '<' not in u}   # drop sentence punctuation; skip templates like /data/<study>/
        except Exception as e:
            fails.append(f'{path}: does not parse ({type(e).__name__})')

    # every link on every page
    origin = {}
    for url, html in pages.items():
        for u in links(html):
            absu = urllib.parse.urljoin(url, u)
            origin.setdefault(absu.split('#')[0], url)
    for t in targets:
        origin.setdefault(t.split('#')[0], 'feeds/endpoints')
    todo = sorted(u for u in origin if u.startswith(('http://', 'https://')) and u not in NAMESPACE_URLS
                  and not u.startswith(('https://gc.zgo.at', 'http://gc.zgo.at')))
    with ThreadPoolExecutor(8) as ex:
        results = dict(zip(todo, ex.map(probe, todo)))
    internal = external = 0
    for u, (st, final, errname) in results.items():
        is_int = urllib.parse.urlparse(u).hostname in (host, 'www.' + host)
        internal += is_int
        external += not is_int
        where = origin[u]
        if st == 200 or (200 <= st < 400):
            continue
        if is_int:
            fails.append(f'{u} (on {where}): HTTP {st or errname}')
        elif st == 0 and 'unable to get local issuer certificate' in errname:
            # The site sends an incomplete certificate chain (no intermediate). Browsers fetch the missing piece and
            # open the page normally; Python cannot. An expired, wrong-name or self-signed certificate still fails.
            warns.append(f'external {u} (on {where}): certificate chain incomplete; browsers usually open it (unverified)')
        elif st == 0 and 'Errno 101' in (errname or ''):
            # "Network is unreachable": the checking machine has no route to that host (for example an IPv6-only
            # site). That says nothing about the link, so it is listed as unverified instead of failing the run.
            warns.append(f'external {u} (on {where}): not reachable from the checking machine (unverified)')
        elif archive_pending(u, st, errname):
            # A new study's Internet Archive copy takes hours to a few days to appear (the archive workflow requests it
            # and the daily audit tracks each missing copy), and archive.org sometimes refuses the runner. Not a broken link.
            warns.append(f'external {u} (on {where}): Internet Archive copy not there yet or archive.org not answering (the daily audit tracks it)')
        elif st in (404, 410) or st == 0:
            fails.append(f'external {u} (on {where}): {"HTTP " + str(st) if st else errname or "no answer"}')
        elif st in BOT_WALL:
            warns.append(f'external {u}: HTTP {st}, site refuses automated checks (unverified)')
        else:
            warns.append(f'external {u} (on {where}): HTTP {st}')

    # hreflang reciprocity
    alts = 0
    for url, html in pages.items():
        for lang, href in re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', html):
            alts += 1
            if href == url:
                continue
            st, _, other = fetch(href) if href not in pages else (200, href, pages[href])
            if st != 200:
                fails.append(f'hreflang {lang} on {url} -> {href}: HTTP {st}')
            elif f'href="{url}"' not in other:
                fails.append(f'hreflang {lang} on {url} -> {href}: does not link back')
    notes.append(f'{len(pages)} sitemap pages, {internal} internal and {external} external links checked, '
                 f'{alts} hreflang links')
    return fails, warns, notes


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='https://theeconomicnode.com')
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    fails, warns, notes = run(a.base)
    L = [f'# Link audit, {dt.date.today().isoformat()}', '',
         '**Result: ' + ('no broken links' if not fails else f'{len(fails)} problem(s)') + '**', '']
    if fails:
        L += ['## Problems', ''] + [f'- {f}' for f in sorted(fails)] + ['']
    if warns:
        L += ['## To look at (not failures)', ''] + [f'- {w}' for w in sorted(warns)] + ['']
    L += ['## Notes', ''] + [f'- {n}' for n in notes]
    text = '\n'.join(L) + '\n'
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, 'w').write(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write(text)
    print(text)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
