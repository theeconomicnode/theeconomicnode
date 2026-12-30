"""Independent archiving at publication (founder decision, December 10, 2026).

After each deploy, saves every published study's page, research-materials page, data download and code files to
the Internet Archive (Save Page Now), unless a capture newer than the study's current version already exists, and
asks Software Heritage to archive the public repository (code and data). The study page's layer 3 links to these
archives ("Independent copies", build.py archive_links). Anonymous endpoints only; no keys. Never fails the deploy:
it reports what it saved, skipped or could not save.

  python3 tools/archive.py            save what is missing
  python3 tools/archive.py --dry-run  list what would be saved
"""
import json, os, sys, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import reuse as REUSE  # noqa: E402

UA = {'User-Agent': 'TheEconomicNode-archiver/1.0 (+https://theeconomicnode.com/)'}


def get(url, method='GET', timeout=90):
    req = urllib.request.Request(url, method=method, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read().decode('utf-8', 'replace')


def targets(site, reg):
    b = site['base_url']; out = []
    for s in reg['studies']:
        if not s.get('published'): continue
        src = os.path.join(ROOT, 'studies', s['slug'])
        if not os.path.isdir(src): continue
        sj = json.load(open(os.path.join(src, 'study.json'), encoding='utf-8'))
        since = (sj.get('updated') or sj.get('date') or s.get('date', '')).replace('-', '')
        url = f'{b}/research/{s["slug"]}/'
        urls = [url, url + 'materials/'] + ([REUSE.download_url(site, s, sj)] if REUSE.download_files(ROOT, s['slug']) else [])
        code = os.path.join(src, 'code')
        if os.path.isdir(code):
            urls += [f'{url}code/{f}' for f in sorted(os.listdir(code)) if os.path.isfile(os.path.join(code, f))]
        out += [(u, since) for u in urls]
    return out


def captured_since(url, since):
    try:
        _, body = get('https://archive.org/wayback/available?' + urllib.parse.urlencode({'url': url, 'timestamp': since}), timeout=30)
        snap = (json.loads(body).get('archived_snapshots') or {}).get('closest') or {}
        return bool(snap.get('available')) and snap.get('timestamp', '')[:8] >= since
    except Exception:
        return False


def main(argv):
    dry = '--dry-run' in argv
    site = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
    reg = json.load(open(os.path.join(ROOT, 'studies.json'), encoding='utf-8'))
    report = []
    for url, since in targets(site, reg):
        if captured_since(url, since):
            report.append(('already archived', url)); continue
        if dry:
            report.append(('would save', url)); continue
        try:
            status, _ = get('https://web.archive.org/save/' + url, timeout=180)
            report.append((f'saved ({status})', url))
        except Exception as e:
            report.append((f'not saved ({str(e)[:60]})', url))
        time.sleep(15)   # Save Page Now limits anonymous requests
    repo = 'https://github.com/' + site.get('repo', 'theeconomicnode/theeconomicnode')
    if not dry:
        try:
            status, body = get(f'https://archive.softwareheritage.org/api/1/origin/save/git/url/{repo}/', method='POST', timeout=60)
            report.append((f'Software Heritage save request ({json.loads(body).get("save_request_status", status)})', repo))
        except Exception as e:
            report.append((f'Software Heritage request failed ({str(e)[:60]})', repo))
    try:   # is the origin browsable yet (the page's layer 3 links to it)?
        _, body = get(f'https://archive.softwareheritage.org/api/1/origin/{repo}/visit/latest/', timeout=60)
        v = json.loads(body)
        report.append((f'Software Heritage latest visit {v.get("date", "?")[:10]} ({v.get("status", "?")})', repo))
    except Exception as e:
        report.append((f'Software Heritage has no visit yet ({str(e)[:60]})', repo))
    lines = [f'- {what}: {u}' for what, u in report]
    print('\n'.join(lines))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write('## Independent archiving\n\n' + '\n'.join(lines) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
