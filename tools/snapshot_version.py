#!/usr/bin/env python3
"""snapshot_version.py: keep a study's current version online, unchanged, before a new version replaces it.

  python3 tools/snapshot_version.py studies/<slug>

Run it on main's state of the study, BEFORE editing the package for the new version. It builds the site, then copies the
built English study page and the package files it serves (everything under dist/research/<slug>/ except social cards
and latest-data files) to versions/<slug>/<version>/ with SNAPSHOT.json. build.py serves the copy at
/research/<slug>/v<version>/ as a superseded version (versions/README.md). Refuses to overwrite an existing copy.
"""
import re, datetime as dt, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main(argv):
    if len(argv) != 1: sys.exit(__doc__)
    src = os.path.abspath(argv[0]); slug = os.path.basename(src.rstrip('/'))
    sj = json.load(open(os.path.join(src, 'study.json'), encoding='utf-8'))
    ver = str(sj.get('version') or '').strip()
    if not ver: sys.exit('study.json has no version')
    out = os.path.join(ROOT, 'versions', slug, ver)
    if os.path.exists(out): sys.exit(f'{out} already exists: a snapshot is never overwritten')
    subprocess.run([sys.executable, '-B', os.path.join(ROOT, 'build.py')], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    built = os.path.join(ROOT, 'dist', 'research', slug)
    if not os.path.isfile(os.path.join(built, 'index.html')): sys.exit(f'{built}/index.html not built: is the study published?')
    shutil.copytree(built, out, ignore=lambda d, fs: [f for f in fs if f in ('cards', 'latest', '__pycache__') or f.endswith('.pyc')
                                                    or (d == built and re.fullmatch(r'v\d+(\.\d+)*', f))])  # earlier kept versions are served on their own
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    json.dump({'slug': slug, 'version': ver, 'snapshot_date': dt.date.today().isoformat(), 'built_from_commit': commit},
              open(os.path.join(out, 'SNAPSHOT.json'), 'w'), indent=1)
    print(f'Kept version {ver} of {slug} at versions/{slug}/{ver}/ (served at /research/{slug}/v{ver}/)')

if __name__ == '__main__':
    main(sys.argv[1:])
