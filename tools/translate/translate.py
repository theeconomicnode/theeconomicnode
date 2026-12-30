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
  python3 tools/translate/translate.py changes /research/<slug>/ --since origin/main [--lang es]
                                                                      after prepare: the changed strings only, each with its English and
                                                                      translation before, and the strings that use the same terms
  python3 tools/translate/translate.py resend [--write]               translations live with changed strings not reviewed yet, with a rough
                                                                      cost; --write touches their files so a claude/translations-* pull
                                                                      request sends just those strings in the next batch
  python3 tools/translate/translate.py impact --base origin/main      English-edit guard (CI, free): which translations this
                                                                      branch's English edits would take offline and send back
                                                                      for review, with a rough cost; never fails
  python3 tools/translate/translate.py freeze --base origin/main --repo OWNER/REPO [--branch B] [--override]
                                                                      English-freeze gate (CI): fails if this branch edits the English
                                                                      of a page whose review batch is out and not yet collected

prepare and check build the site first (python3 build.py), because segments are read from the built English page.
After prepare, fill every empty "tr" in the .json files (keep "en" untouched), following translations/README.md and
translations/GLOSSARY.md, then run check. The outside review runs in CI on the pull request (tools/translate/review.py).
"""
import argparse, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import translation as T, changed as C

def build():
    r = subprocess.run([sys.executable, os.path.join(T.ROOT, 'build.py')], cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode: sys.exit('build.py failed:\n' + r.stdout + r.stderr)

def english(path):
    doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
    if doc is None: sys.exit(f'{path} is not a built page. Is the study published in studies.json, and the path right?')
    return doc

def at_ref(f, ref):
    """A translation file as it is at a git ref, or None."""
    r = subprocess.run(['git', 'show', f'{ref}:{os.path.relpath(f, T.ROOT)}'], cwd=T.ROOT, capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None

def changes(a):
    """The translator's worksheet: only the strings of a prepared page whose English changed since --since."""
    import difflib, review as R
    path = '/' + a.path.strip('/') + '/'; glossary = open(R.GLOSSARY, encoding='utf-8').read()
    for lang in a.lang:
        t = T.load(T.tfile(path, lang)); old = at_ref(T.tfile(path, lang), a.since)
        if not (t and old): print(f'## {lang}: no translation at {a.since} (a new page: translate all of it)\n'); continue
        new, was = t['segments'], old['segments']; ok, nk = [C.key(s) for s in was], [C.key(s) for s in new]
        nums, why = C.scope(new, ok, was)
        if not nums: print(f'## {lang}: {why}; ' + ('nothing to do' if ok == nk else 'read the whole page again, not only the empty strings') + '\n'); continue
        prev = {j: was[i1:i2] for i1, i2, j1, j2 in C.hunks(ok, nk)[0] for j in range(j1, j2)}
        print(f'## {lang}: {len(nums)} of {len(new)} strings\n')
        for i in nums:
            s = new[i - 1]; b = max(prev.get(i - 1) or [], key=lambda x: difflib.SequenceMatcher(None, x['en'], s['en']).ratio(), default=None)
            if b is None and nk[i - 1] in ok: print(f'[{i}] ({s["kind"]}) repeats a changed string: keep the two the same\nEN: {s["en"]}\nTR: {s["tr"]}\n'); continue
            print(f'[{i}] ({s["kind"]})' + (f'\nEN before: {b["en"]}\nTR before: {b["tr"]}' if b else ' new') + f'\nEN now: {s["en"]}\nTR now: {s["tr"] or "(to translate)"}\n')
        print('Same terms or next to them (reviewed; use the same words):\n')
        for i in C.context(new, nums, glossary): print(f'[{i}] EN: {new[i - 1]["en"]}\n    TR: {new[i - 1]["tr"]}')
        print()

def part_cost(n):
    """Rough USD, batch price, to review n changed strings of one page in one language: fitted on the 52 partial reviews of
    December 2026 (the fixed prompt and context, about 1,900 tokens of answer, and about 300 more per string)."""
    return 0.022 + 0.0018 * n

def resend(a):
    """Live translations whose English changed and whose changed strings no review has read (merged before the review came back)."""
    import review as R
    n = 0; cost = 0.0; whole = 0
    work = R.pending(); old = []
    if a.older: old = [(p, d, l) for p, d, l, _, done in R.delta_pending_pages() if not done]
    for path, doc, lang in (old if a.older else work):
        if lang not in a.lang: continue
        t = T.load(T.tfile(path, lang))
        if a.older: nums, why = R.never_read(path, lang, t, T.load(T.rfile(path, lang))), 'the reviewed text is not in git'
        elif R.rounds_done(path, lang, t): continue          # this English had its one round
        else: nums, why = R.changed_scope(path, lang, t)
        if nums == []: continue
        if a.older and nums: nums = R.delta_numbers(path, lang, t, T.load(T.rfile(path, lang)))   # with the fixes recorded on the same page
        if not nums: whole += 1; print(f'{T.tr_path(path, lang)}: whole page ({why}); not included'); continue
        n += 1; cost += part_cost(len(nums)); print(f'{T.tr_path(path, lang)}: {len(nums)} of {len(t["segments"])} strings')
        if a.write:
            f = T.tfile(path, lang); s = open(f, encoding='utf-8').read()
            m = subprocess.run(['git', 'show', f'origin/main:{os.path.relpath(f, T.ROOT)}'], cwd=T.ROOT, capture_output=True, text=True)
            if m.returncode or m.stdout != s: continue      # this branch already carries the file
            with open(f, 'w', encoding='utf-8') as fh: fh.write(s[:-1] if s.endswith('\n') else s + '\n')   # same content; the branch now carries the file
    print(f'{n} translation(s) with changed strings to review, about ${cost:.2f} at batch prices' + (f'; {whole} need a whole-page review' if whole else '') + '.')

def delta(a):
    import review as R
    path = '/' + a.path.strip('/') + '/'
    for lang in a.lang:
        f = T.tfile(path, lang)
        if not os.path.isfile(f): continue
        r = T.load(T.rfile(path, lang))
        if r and (a.segments or a.since) and r.get('source_sha256') != R.source_sha(T.load(f)):
            nums, why = R.changed_scope(path, lang, T.load(f))
            print(f'{lang}: nothing to record: the English changed, and the next review batch finds the changed strings itself ('
                  + (f'{len(nums)} strings: {nums}' if nums else f'whole page: {why}') + ')'); continue
        if a.close_fixed and not (a.segments or a.since):
            print(f'{lang}: marked fixed: {T.close_fixed(path, lang) or "nothing (no minimal-diff review is pending)"}'); continue
        if a.segments: segs = [int(x) for x in a.segments.split(',')]
        elif a.since:
            r = subprocess.run(['git', 'show', f'{a.since}:{os.path.relpath(f, T.ROOT)}'], cwd=T.ROOT, capture_output=True, text=True)
            if r.returncode: print(f'{lang}: no file at {a.since}'); continue
            old = json.loads(r.stdout)['segments']; new = T.load(f)['segments']
            seen = {(x['en'], x['tr']) for x in old}; segs = [i for i, y in enumerate(new, 1) if (y['en'], y['tr']) not in seen]
        else: sys.exit('give --segments or --since')
        n = len(T.load(f)['segments']); bad = [x for x in segs if not 0 < x <= n]
        if bad: print(f'{lang}: segment number(s) {bad} outside 1..{n}; nothing recorded'); continue
        ok = T.record_delta(path, lang, segs, a.reason)
        print(f'{lang}: ' + (f'recorded {len(segs)} segment(s) {segs}' if ok else 'nothing to record (no review or no change)'))
        if ok and a.close_fixed: print(f'{lang}: marked fixed: {T.close_fixed(path, lang)}')

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('prepare'); p.add_argument('path'); p.add_argument('--lang', nargs='+', default=list(T.LANGS))
    p.add_argument('--force', action='store_true', help='prepare a new page that is not settled yet (translate.py settle)')
    sub.add_parser('todo')
    st = sub.add_parser('settle', help='record that a published page has settled (cold read done, nothing pending)')
    st.add_argument('path'); st.add_argument('--note', required=True, help='the cold read: who/what read it, and the outcome')
    c = sub.add_parser('check'); c.add_argument('--strict', action='store_true'); c.add_argument('--no-build', action='store_true')
    c.add_argument('--base', help='ref of the base branch: translations that were complete there and went out of date only because this branch edits the English are WAIT (offline until retranslated), not FAIL (founder, Dec 21, 2026); so are translations already out of date on the base that this branch does not edit')
    ch = sub.add_parser('changes', help='the changed strings of a prepared page, before and after, for the translator')
    ch.add_argument('path'); ch.add_argument('--lang', nargs='+', default=list(T.LANGS)); ch.add_argument('--since', metavar='REF', default='origin/main')
    rs = sub.add_parser('resend', help='live translations whose changed strings no review has read'); rs.add_argument('--write', action='store_true')
    rs.add_argument('--older', action='store_true', help='instead, pages recorded as reviewed with translate.py delta before Dec 28, 2026 that hold strings no review has read')
    rs.add_argument('--lang', nargs='+', default=list(T.LANGS))
    i = sub.add_parser('impact'); i.add_argument('--base', required=True)
    dl = sub.add_parser('delta', help='record translation edits on unchanged English (answers to findings); changed English is found by review.py itself')
    dl.add_argument('path'); dl.add_argument('--lang', nargs='+', default=list(T.LANGS)); dl.add_argument('--reason', required=True)
    dl.add_argument('--segments', help='1-based segment numbers, e.g. 4,5 (default: those that differ from the translation at --since)')
    dl.add_argument('--close-fixed', action='store_true', help='mark the open critical/major findings fixed (their segments were edited); with no --segments/--since, only that')
    dl.add_argument('--since', metavar='REF', help='git ref holding the earlier translation file; changed segments are found by comparing it')
    fz = sub.add_parser('freeze'); fz.add_argument('--base', required=True); fz.add_argument('--repo', required=True)
    fz.add_argument('--branch', default=''); fz.add_argument('--override', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'changes': return changes(a)
    if a.cmd == 'resend': return resend(a)
    if a.cmd == 'delta':
        return delta(a)
    if a.cmd == 'impact':
        return impact(a.base)
    if a.cmd == 'freeze':
        return freeze(a.base, a.repo, a.branch, a.override)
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
        wait = 0
        for path in T.pages_with_translations():
            doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
            for lang in T.LANGS if doc else ():
                r = T.load(T.rfile(path, lang)); t = T.load(T.tfile(path, lang))
                wait += bool(r and t and r.get('source_sha256') != T.source_sha(t) and T.status(path, doc, lang)[0] == 'unreviewed')
        if wait: print(f'{wait} live translation(s) have changed strings no review has read (translate.py resend).')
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
    stale, behind = set(), set()
    if getattr(a, 'base', None):
        res = english_changes(a.base, behind)
        if res: stale = {(pg, lg) for pg, langs in res[0] for lg in langs}
    touched = touched_files(a.base) if getattr(a, 'base', None) else None
    fail = soft = 0
    for path in T.pages_with_translations():
        doc = T.source_doc(os.path.join(T.ROOT, 'dist'), path)
        if doc is None:
            print(f'NOTE {path}: English page not published; its translations wait'); continue
        for lang in T.LANGS:
            st, details = T.status(path, doc, lang)
            if st == 'missing': continue
            word = {'ready': 'PASS', 'unreviewed': 'WAIT', 'blocked': 'WAIT'}.get(st, 'FAIL')
            if st == 'incomplete' and is_held(path, lang):
                word = 'WAIT'; details = [held_note(path, lang)] + list(details)
            elif st == 'incomplete' and T.map_only_words_missing(path, doc, lang):
                word = 'WAIT'; details = ['the map stays live; its new strings show in English until the next translation pass'] + list(details)
            elif st == 'incomplete' and (path, lang) in stale:
                word = 'WAIT'; details = ['English changed on this branch: the translation goes offline until the next translation pass'] + list(details)
            elif st == 'incomplete' and T.tr_path(path, lang) in behind and touched is not None and os.path.relpath(T.tfile(path, lang), T.ROOT) not in touched:
                word = 'WAIT'; details = ['already out of date on the base branch, and this branch does not edit the translation: the next translation pass refreshes it'] + list(details)
            if st in ('unreviewed', 'blocked') and lang in T.interim_langs(path): details = [f'published as an INTERIM page (machine-translated, {"reviewed once" if T.text_reviewed(path, lang, st) else "present text not reviewed yet"}; English is the official version; translations/interim.json)'] + list(details)
            print(f'{word} {T.tr_path(path, lang)}: {st}')
            for d in details[:8]: print('     ' + d)
            if len(details) > 8: print(f'     ... and {len(details) - 8} more')
            lint = T.lint_pairs(*T.lint_inputs(doc, path, lang)) if st != 'incomplete' else []
            for n, m in lint[:6]: print(f'     LINT [{n}] {m}')
            if len(lint) > 6: print(f'     ... and {len(lint) - 6} more LINT warnings (not a failure)')
            if word == 'FAIL': fail = 1
            if word == 'WAIT': soft = 1
    if os.path.isfile(os.path.join(T.TDIR, '_batch.json')):
        print('WAIT a review batch is pending (translations/_batch.json); the hourly workflow collects it'); soft = 1
    if fail: print('Mechanical check failed: fix the translations above (numbers, links, formatting or missing text).')
    sys.exit(1 if fail or (a.strict and soft) else 0)

def touched_files(base):
    """The files under translations/ this branch changes since it left base, or None when git cannot say (then nothing
    is excused). A translation that is out of date and not in this set went out of date on the base branch, usually
    because a study correction merged there: it must not turn every other pull request red (Dec 28, 2026)."""
    r = subprocess.run(['git', '-c', 'core.quotePath=false', 'diff', '--name-only', '--no-renames', f'{base}...HEAD', '--', 'translations'],
                       cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode: print(f'Cannot compare with {base}: {r.stderr.strip()[:200]}'); return None
    return set(r.stdout.splitlines())

def held_rules():
    """translations/held.json: languages whose study pages are held on purpose (founder, audit item T3, Dec 20, 2026, kept
    Dec 22, 2026). {"study_pages": {"langs": [...], "reason": "..."}}. Returns ({lang}, reason)."""
    import json
    try: d = json.load(open(os.path.join(T.TDIR, 'held.json'), encoding='utf-8')).get('study_pages', {})
    except (OSError, ValueError): return set(), ''
    return set(d.get('langs', [])), d.get('reason', '')

def is_held(path, lang):
    """True for an incomplete study-page translation in a held language: it stays offline (build.py refuses incomplete
    pages) but is reported as WAIT, not FAIL, so the held languages never turn the check red on other languages' pull requests."""
    langs, _ = held_rules()
    return lang in langs and path.startswith('/research/') and path != '/research/'

def held_note(path, lang):
    return 'held on purpose, not a failure: ' + (held_rules()[1] or 'study pages in this language wait for the founder')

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

ROUNDS_FACTOR = 1.0    # one review round only since Dec 23, 2026 (rounds 2-3 used to add about 45%; daily API audits, Dec 2026)

def incomplete_at(root):
    """The translations the checkout at root itself reports as out of date, judged by its own tools and its own build, as
    a set of page paths (/es/data/); None when that check did not finish."""
    r = subprocess.run([sys.executable, 'tools/translate/translate.py', 'check', '--no-build'], cwd=root, capture_output=True, text=True)
    if r.returncode not in (0, 1) or not re.search(r'^(PASS|WAIT|FAIL) ', r.stdout, re.M) or 'Traceback' in r.stderr: return None
    return set(re.findall(r'^(?:FAIL|WAIT) (\S+): incomplete$', r.stdout, re.M))

def english_changes(base, behind=None):
    """Builds the English site at base and at this branch. Returns (lost, kept, cost) or None when the base cannot be
    built: lost = [(page, [langs])] for every translation complete at base that goes out of date here; kept = how many
    translations carried over (spelling, link or spacing edits only); cost = rough USD to review the lost ones again."""
    import shutil, tempfile
    build()
    tmp = tempfile.mkdtemp()
    try:
        wt = os.path.join(tmp, 'base')
        r = subprocess.run(['git', 'worktree', 'add', '-q', '--detach', wt, base], cwd=T.ROOT, capture_output=True, text=True)
        if r.returncode: print(f'English-edit guard skipped: cannot check out {base} ({r.stderr.strip()[:200]})'); return None
        b = subprocess.run([sys.executable, 'build.py'], cwd=wt, capture_output=True, text=True)
        if b.returncode: print('English-edit guard skipped: build.py fails at the base'); return None
        if behind is not None: behind |= incomplete_at(wt) or set()   # the caller wants what was already out of date there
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
                if None in after and T.map_only_words_missing(path, new, lang): kept += 1   # a new study on the map: the page stays live
                elif None in after:
                    langs.append(lang)
                    rec = T.load(T.rfile(path, lang)) or {}
                    whole = (rec.get('cost_usd') or 0.05) * ROUNDS_FACTOR
                    # only the changed strings are reviewed again (changed.py), unless they are most of the page
                    n = after.count(None); cost += min(whole, part_cost(n)) if rec and n <= C.MAX_SHARE * len(after) else whole
                elif carried: kept += 1
            if langs: lost.append((path, langs))
        return lost, kept, cost
    finally:
        subprocess.run(['git', 'worktree', 'remove', '--force', os.path.join(tmp, 'base')], cwd=T.ROOT, capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)

def impact(base):
    """English-edit guard (founder, Dec 17, 2026, to cut cost). Lists every translation that is complete at base but goes
    out of date on this branch: each goes offline and back to round 1 of the outside review in the next nightly batch.
    Spelling-, link- and spacing-only edits are carried over (translation.carry_tr) and listed as kept. Writes a summary
    (and $GITHUB_STEP_SUMMARY in CI) and always exits 0: a correction may need it; the point is to group edits into one
    change (translations/README.md). The hard stop for pages whose review batch is out is `freeze`."""
    res = english_changes(base)
    if res is None: return
    lost, kept, cost = res
    n = sum(len(l) for _, l in lost)
    lines = ['## English-edit guard (translations)', '']
    if n:
        lines += [f'This branch changes the English of {len(lost)} translated page(s): **{n} translation(s) go offline until '
                  f'their changed strings are translated**; only those strings are reviewed again, in the next nightly batch (about **${cost:.2f}**).', '']
        lines += [f'- `{p}`: {" ".join(l)}' for p, l in lost]
        lines += ['', 'Finish every planned English edit to these pages in this one change, and edit them again only for a '
                  'correction or something that cannot wait (translations/README.md, "Finish the English before translating").']
        print(f'::warning title=English-edit guard::{n} translation(s) on {len(lost)} page(s) go offline until the changed strings are translated '
              f'(about ${cost:.2f}). Group English edits to translated pages into one change.')
    else:
        lines.append('No translation goes out of date.')
    if kept:
        lines.append(f'\n{kept} translation(s) kept as reviewed: their English changed only in spelling, link addresses or spacing.')
    print('\n'.join(lines))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as fh: fh.write('\n'.join(lines) + '\n')

WINDOW_DAY = 0   # Dec 27, 2026: the Monday-only window (0 = Monday, New York time) is back (founder, cost); lifted Dec 23, 2026, restored Dec 27, 2026. None = any day

def window_open(now=None):
    """Restored Dec 27, 2026 (founder): open on Mondays only while WINDOW_DAY = 0 (None = always open; it was lifted Dec 23, 2026). English edits to translated pages merge on one day a week (founder, Dec 20, 2026, to cut review cost: each restart
    of a page sends every language back to round 1; a full restart of all pages costs about $15-20). Open on Mondays,
    New York time, so the edits ride in that night's batch. Returns (open, day name)."""
    import datetime, zoneinfo
    now = now or datetime.datetime.now(zoneinfo.ZoneInfo('America/New_York'))
    return WINDOW_DAY is None or now.weekday() == WINDOW_DAY, now.strftime('%A')

def frozen_pages(lost, batches):
    """English-freeze rule (founder, Dec 19, 2026, to cut review cost). lost = [(page, [langs])] this branch takes offline;
    batches = {branch: [(page, lang)]} for every open pull request whose review batch is out and not yet collected.
    Returns [(page, lang, branch)] for each translation whose review is in flight and whose English this branch edits:
    an edit now would make the batch result useless (collect drops a batch whose text changed) and restart round 1."""
    out = []
    for page, langs in lost:
        for br, items in sorted(batches.items()):
            for p, l in items:
                if p == page and l in langs: out.append((page, l, br))
    return out

def pending_batches(repo, exclude=''):
    """{branch: [(page, lang)]} read from translations/_batch.json on every open same-repository pull request (gh api)."""
    import base64, json
    def gh(path):
        r = subprocess.run(['gh', 'api', path], capture_output=True, text=True)
        return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None
    out = {}
    prs = gh(f'repos/{repo}/pulls?state=open&per_page=100') or []
    for pr in prs:
        if pr['head']['repo']['full_name'] != repo or pr['head']['ref'] == exclude: continue
        f = gh(f'repos/{repo}/contents/translations/_batch.json?ref={pr["head"]["ref"]}')
        if not f or 'content' not in f: continue
        try: items = json.loads(base64.b64decode(f['content']))['items']
        except (ValueError, KeyError): continue
        out[pr['head']['ref']] = [(i['page'], i['lang']) for i in items]
    return out

def adds_new_study(base):
    """True when this branch publishes a study that is not at base: a new studies/<slug>/index.html, or a new entry in
    studies.json. A release makes the generated index pages (research, reading paths, data, glossary and so on) change, but
    that is a publication, not an English correction, so the Monday window does not apply to it (founder, Dec 27, 2026)."""
    r = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=A', f'{base}...HEAD', '--', 'studies/*/index.html'],
                       cwd=T.ROOT, capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip(): return True
    def slugs(text):
        try: return {x.get('slug') or x.get('id') for x in json.loads(text).get('studies', []) if x.get('published')}
        except (ValueError, AttributeError, TypeError): return set()
    old = subprocess.run(['git', 'show', f'{base}:studies.json'], cwd=T.ROOT, capture_output=True, text=True)
    if old.returncode: return False
    try: new = open(os.path.join(T.ROOT, 'studies.json'), encoding='utf-8').read()
    except OSError: return False
    return bool(slugs(new) - slugs(old.stdout))

def freeze(base, repo, branch, override):
    """English-freeze gate (CI, pull requests to main). Fails when this branch edits the English of a page whose
    translations are in a review batch that has not been collected. Pass the pull request label english-correction
    (override) for a correction that cannot wait; it then only warns. Retry after the hourly collection."""
    res = english_changes(base)
    if res is None: return
    lost, _, _ = res
    hits = frozen_pages(lost, pending_batches(repo, exclude=branch)) if lost else []
    lines, extra = ['## English-freeze gate (translations)', ''], []
    is_open, day = window_open()
    new_study = bool(lost) and not is_open and adds_new_study(base)
    if new_study: print('This branch publishes a new study: the Monday English window does not apply to a release (founder, Dec 27, 2026).')
    off_window = bool(lost) and not is_open and not new_study
    if off_window:
        n = sum(len(l) for _, l in lost)
        lines += [f'This branch edits the English of {len(lost)} translated page(s) ({n} translations restart review) and today is {day}: '
                  'English edits to translated pages merge on Mondays (New York time), so a week of edits shares one restart '
                  '(founder, December 20, 2026). Run this check again on Monday, or for a correction that cannot wait add the pull '
                  'request label `english-correction`.', '']
        print('\n'.join(lines))
        if override: print('::warning title=English weekly window::overridden by the english-correction label')
        else: print(f'::error title=English weekly window::English edits to translated pages merge on Mondays (today is {day}); rerun on Monday')
        extra, lines = lines[2:], ['## English-freeze gate (translations)', '']
    if not hits:
        lines.append('No translation review batch is waiting on a page this branch edits.')
        print('\n'.join(lines))
    else:
        pages = sorted({p for p, _, _ in hits})
        lines += [f'This branch edits the English of {len(pages)} page(s) whose translation review batch is out and not yet collected:', '']
        lines += [f'- `{p}`: {" ".join(sorted({l for q, l, _ in hits if q == p}))} (batch on `{sorted({b for q, _, b in hits if q == p})[0]}`)' for p in pages]
        lines += ['', 'Merging now would waste the batch that is paid for and send every language back to round 1. Wait for the hourly '
                  'collection (the batch file disappears from that branch), then merge. For a correction that cannot wait, add the pull '
                  'request label `english-correction`.']
        print('\n'.join(lines))
        if override:
            print('::warning title=English-freeze gate::overridden by the english-correction label')
        else:
            print(f'::error title=English-freeze gate::{len(pages)} page(s) have a translation review batch in flight; merge after it is collected')
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as fh: fh.write('\n'.join(lines[:2] + extra + lines[2:]) + '\n')
    if (hits or off_window) and not override: sys.exit(1)

if __name__ == '__main__':
    main()
