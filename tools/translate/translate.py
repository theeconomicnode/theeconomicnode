#!/usr/bin/env python3
"""
translate.py: prepare and check the translations of published pages (es, pt-BR, zh-Hans, ja, ko, tr, vi,
hi, id, de; see translations/README.md).

  python3 tools/translate/translate.py prepare /research/<slug>/      write or refresh translations/research/<slug>/<lang>.json for every language
  python3 tools/translate/translate.py prepare /methods/notes/<n>/ --lang es
  python3 tools/translate/translate.py prepare /about/                  a site page (/research/, /about/, /subscribe/; translation.SITE_PAGES)
  python3 tools/translate/translate.py prepare /_home/                  the language landing pages (/es/, /pt/, ...): translations/_home/source.html
  python3 tools/translate/translate.py check                          check every translation (CI); exit 1 on a mechanical error
  python3 tools/translate/translate.py check --strict                 also exit 1 if any translation is unreviewed or blocked
  python3 tools/translate/translate.py todo                           list published pages whose translations are missing or out of date

prepare and check build the site first (python3 build.py), because segments are read from the built English page.
After prepare, fill every empty "tr" in the .json files (keep "en" untouched), following translations/README.md and
translations/GLOSSARY.md, then run check. The outside review runs in CI on the pull request (tools/translate/review.py).
"""
import argparse, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T

def build():
    r = subprocess.run([sys.executable, os.path.join(T.ROOT, 'build.py')], cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode: sys.exit('build.py failed:\n' + r.stdout + r.stderr)

def english(path):
    doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
    if doc is None: sys.exit(f'{path} is not a built page. Is the study published in studies.json, and the path right?')
    return doc

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('prepare'); p.add_argument('path'); p.add_argument('--lang', nargs='+', default=list(T.LANGS))
    sub.add_parser('todo')
    c = sub.add_parser('check'); c.add_argument('--strict', action='store_true'); c.add_argument('--no-build', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'prepare':
        path = '/' + a.path.strip('/') + '/'
        build(); doc = english(path)
        for lang in a.lang:
            f, todo = T.prepare(path, doc, lang)
            print(f'{os.path.relpath(f, T.ROOT)}: {todo} segment(s) to translate')
        return
    if a.cmd == 'todo':
        n = 0
        sys.path.insert(0, T.ROOT); import build as B
        B.build()
        pages = [f'/research/{x["slug"]}/' for x in B.REG['studies'] if x.get('published')] + [m['path'] for m in B.NOTES] + list(T.SITE_PAGES) + [T.HOME]
        print(f'{len(pages)} published page(s) checked (with the site pages {", ".join(T.SITE_PAGES)} and the language landing pages, {T.HOME}).')
        backfill = []
        for path in pages:
            doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
            if doc is None: continue
            states = {lang: T.status(path, doc, lang)[0] for lang in T.LANGS}
            # a language added after this page was translated (founder, Dec 16, 2026: five more languages): its missing
            # translations are backfill, paced so the review key's spend limit is never hit (translations/README.md)
            late = [l for l, st in states.items() if st == 'missing'] if any(st != 'missing' for st in states.values()) else []
            if late: backfill.append((path, late))
            for lang, st in states.items():
                if lang in late: continue
                if st in ('missing', 'incomplete'): print(f'{path} {lang} {st}'); n += 1
                # merged with open review findings: build.py keeps it offline until the findings are fixed or declined
                elif st == 'blocked': print(f'{path} {lang} blocked (fix or decline the findings in review-{lang}.json)'); n += 1
        print(f'{n} translation(s) to prepare.' if n else 'Every published page is translated.')
        if backfill:
            # the landing pages and site pages first (short, and they make a language reachable), then studies, then notes
            first = [T.HOME] + list(T.SITE_PAGES)
            backfill.sort(key=lambda x: (first.index(x[0]) if x[0] in first else len(first), not x[0].startswith('/research/')))
            path, late = backfill[0]
            print(f'Backfill: {len(backfill)} page(s) lack languages added later. Next (at most one per run, after the work above): '
                  f'{path} {" ".join(late)}')
        return
    if not a.no_build: build()
    fail = soft = 0
    for path in T.pages_with_translations():
        doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
        if doc is None:
            print(f'NOTE {path}: English page not published; its translations wait'); continue
        for lang in T.LANGS:
            st, details = T.status(path, doc, lang)
            if st == 'missing': continue
            word = {'ready': 'PASS', 'unreviewed': 'WAIT', 'blocked': 'WAIT'}.get(st, 'FAIL')
            print(f'{word} {T.tr_path(path, lang)}: {st}')
            for d in details[:8]: print('     ' + d)
            if len(details) > 8: print(f'     ... and {len(details) - 8} more')
            if word == 'FAIL': fail = 1
            if word == 'WAIT': soft = 1
    if os.path.isfile(os.path.join(T.TDIR, '_batch.json')):
        print('WAIT a review batch is pending (translations/_batch.json); the hourly workflow collects it'); soft = 1
    if fail: print('Mechanical check failed: fix the translations above (numbers, links, formatting or missing text).')
    sys.exit(1 if fail or (a.strict and soft) else 0)

if __name__ == '__main__':
    main()
