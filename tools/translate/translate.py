#!/usr/bin/env python3
"""
translate.py: prepare and check the translations of published pages (es, pt-BR, zh-Hans, ja, ko, tr, vi,
hi, id, de; see translations/README.md).

  python3 tools/translate/translate.py prepare /research/<slug>/      write or refresh translations/research/<slug>/<lang>.json for every language
  python3 tools/translate/translate.py prepare /methods/notes/<n>/ --lang es
  python3 tools/translate/translate.py prepare /about/                  a site page (/research/, /about/, /subscribe/, /reading-paths/, /glossary/; translation.SITE_PAGES)
  python3 tools/translate/translate.py prepare /_home/                  the language landing pages (/es/, /pt/, ...): translations/_home/source.html
  python3 tools/translate/translate.py check                          check every translation (CI); exit 1 on a mechanical error
  python3 tools/translate/translate.py check --strict                 also exit 1 if any translation is unreviewed or blocked
  python3 tools/translate/translate.py todo                           list published pages whose translations are missing or out of date
  python3 tools/translate/translate.py impact --base origin/main      English-edit guard (CI, free): which translations this
                                                                      branch's English edits would take offline and send back
                                                                      for review, with a rough cost; never fails

prepare and check build the site first (python3 build.py), because segments are read from the built English page.
After prepare, fill every empty "tr" in the .json files (keep "en" untouched), following translations/README.md and
translations/GLOSSARY.md, then run check. The outside review runs in CI on the pull request (tools/translate/review.py).
"""
import argparse, os, re, subprocess, sys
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
    p.add_argument('--force', action='store_true', help='prepare a new page that is not settled yet (translate.py settle)')
    sub.add_parser('todo')
    st = sub.add_parser('settle', help='record that a published page has settled (cold read done, nothing pending)')
    st.add_argument('path'); st.add_argument('--note', required=True, help='the cold read: who/what read it, and the outcome')
    c = sub.add_parser('check'); c.add_argument('--strict', action='store_true'); c.add_argument('--no-build', action='store_true')
    i = sub.add_parser('impact'); i.add_argument('--base', required=True)
    a = ap.parse_args()
    if a.cmd == 'impact':
        return impact(a.base)
    if a.cmd == 'prepare':
        path = '/' + a.path.strip('/') + '/'
        if T.needs_settling(path) and not a.force:
            sys.exit(f'{path} has not settled yet: do the post-release cold read, then translate.py settle {path} --note "..." '
                     '(translations/README.md, "When a page is first translated")')
        build(); doc = english(path)
        fp = T.dist_file(os.path.join(T.ROOT, 'dist'), path)
        full = open(fp, encoding='utf-8').read() if path != T.HOME and os.path.isfile(fp) else None
        for lang in a.lang:
            f, todo = T.prepare(path, doc, lang, full)
            print(f'{os.path.relpath(f, T.ROOT)}: {todo} segment(s) to translate')
        return
    if a.cmd == 'settle':
        return settle('/' + a.path.strip('/') + '/', a.note)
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
            if T.needs_settling(path):
                print(f'WAIT {path}: not settled yet (after the post-release cold read: translate.py settle {path} --note "...")')
                continue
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

def settle(path, note):
    """Checks what a tool can check before a page's first translation (published; for a study, its reusable texts pass
    the writing standard's standalone check) and records the page in translations/settled.json. The cold read and the
    "no substantive change pending" check (no open pull request changes the page's study folder) are the agent's, and
    the note says how they were done."""
    build(); english(path)
    m = re.match(r'/research/([^/]+)/$', path)
    if m and os.path.isdir(os.path.join(T.ROOT, 'studies', m.group(1))):
        sys.path.insert(0, os.path.join(T.ROOT, 'tools')); import standalone_check as S
        errs = [msg for level, msg in S.check_study(os.path.join(T.ROOT, 'studies', m.group(1))) if level == 'FAIL']
        if errs:
            sys.exit(f'{path}: reusable text fails the writing standard; fix it first (not settled):\n  ' + '\n  '.join(errs))
    T.record_settled(path, note.strip())
    print(f'{path} settled; `todo` lists it from now on.')

ROUNDS_FACTOR = 1.45   # rounds 2-3 cost about 45% on top of round 1 (daily API audits, Dec 2026)

def impact(base):
    """English-edit guard (founder, Dec 17, 2026, to cut cost). Builds the English site at base and at this branch and
    lists every translation that is complete at base but goes out of date here: each goes offline and back to round 1 of
    the outside review in the next nightly batch. Spelling-, link- and spacing-only edits are carried over (translation.
    carry_tr) and listed as kept. Writes a summary (and $GITHUB_STEP_SUMMARY in CI) and always exits 0: a correction
    may need it; the point is to group edits into one change (translations/README.md)."""
    import shutil, tempfile
    build()
    tmp = tempfile.mkdtemp()
    try:
        wt = os.path.join(tmp, 'base')
        r = subprocess.run(['git', 'worktree', 'add', '-q', '--detach', wt, base], cwd=T.ROOT, capture_output=True, text=True)
        if r.returncode: print(f'English-edit guard skipped: cannot check out {base} ({r.stderr.strip()[:200]})'); return
        b = subprocess.run([sys.executable, 'build.py'], cwd=wt, capture_output=True, text=True)
        if b.returncode: print('English-edit guard skipped: build.py fails at the base'); return
        home = T.HOME_SRC
        lost, kept, cost = [], 0, 0.0
        for path in T.pages_with_translations():
            T.HOME_SRC = os.path.join(wt, 'translations', '_home', 'source.html')
            old = T.source_doc(os.path.join(wt, 'dist'), path)
            T.HOME_SRC = home
            new = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
            if old is None or new is None or old == new: continue
            langs = []
            for lang in T.LANGS:
                t = T.load(T.tfile(path, lang))
                if not t: continue
                before, _ = T.match(T.extract(old), t)
                if None in before: continue            # already out of date at base: not this branch's doing
                carried = []
                after, _ = T.match(T.extract(new), t, carried)
                if None in after:
                    langs.append(lang)
                    rec = T.load(T.rfile(path, lang)) or {}
                    cost += (rec.get('cost_usd') or 0.05) * ROUNDS_FACTOR
                elif carried: kept += 1
            if langs: lost.append((path, langs))
        n = sum(len(l) for _, l in lost)
        lines = ['## English-edit guard (translations)', '']
        if n:
            lines += [f'This branch changes the English of {len(lost)} translated page(s): **{n} translation(s) go offline and '
                      f'restart the outside review** at round 1 in the next nightly batch (about **${cost:.2f}** over their rounds).', '']
            lines += [f'- `{p}`: {" ".join(l)}' for p, l in lost]
            lines += ['', 'Finish every planned English edit to these pages in this one change, and edit them again only for a '
                      'correction or something that cannot wait (translations/README.md, "Finish the English before translating").']
            print(f'::warning title=English-edit guard::{n} translation(s) on {len(lost)} page(s) go offline and restart review '
                  f'(about ${cost:.2f}). Group English edits to translated pages into one change.')
        else:
            lines.append('No translation goes out of date.')
        if kept:
            lines.append(f'\n{kept} translation(s) kept as reviewed: their English changed only in spelling, link addresses or spacing.')
        print('\n'.join(lines))
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')
    finally:
        subprocess.run(['git', 'worktree', 'remove', '--force', os.path.join(tmp, 'base')], cwd=T.ROOT, capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    main()
