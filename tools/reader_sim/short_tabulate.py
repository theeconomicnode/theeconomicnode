#!/usr/bin/env python3
"""Grade and tabulate the newcomer-comprehension reads of short texts (README.md "Newcomer comprehension gate").

    python3 tools/reader_sim/short_tabulate.py grader <folder>
    python3 tools/reader_sim/short_tabulate.py tabulate <folder> [--records content/comprehension.json] [--date YYYY-MM-DD] [--dry-run]

<folder> holds what short_items.py briefs wrote (batch_NNN.txt, batch_NNN_items.json) and, from the readers, out_batch_NNN.json.
Code never judges a say-back. `grader` writes grade_batch_NNN.txt, a brief for a second fresh AI session that grades each
say-back correct, partly or wrong against the item's intended meaning and writes grade_out_batch_NNN.json. `tabulate` then
computes per item: a reader is OK when their say-back was graded "correct" (a named stop_phrase is a flag for the writer, not a fail); the item PASSES
when at least 5 of 6 readers are OK (and at least 6 read it). It merges the result into content/comprehension.json, keyed by
the sha256 of the item's exact text: {sha256: {id, passed, readers_ok, n, date, stop_phrases}}. A later edit of the text
changes the hash, so the record no longer applies and tools/comprehension_gate.py asks for a new reading.
"""
import argparse, collections, datetime as dt, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PASS_MIN, N_MIN = 5, 6
# Founder, Dec 21 18:36Z: chart titles and other short titles pass with 5 of 6 correct and at most 1 of 6 misreading ("that's ok
# because the study clarifies"); everything else (posts, findings, bullets, captions, alts...) stays strict: none misreads.
SHORT_TITLE_KINDS = {'chart_title', 'chart_subtitle', 'chart_search_title', 'study_title', 'study_search_title', 'study_reader_question'}
MAX_MISREAD_SHORT = 1
# Founder, Dec 24, 2026 (card "How much ... from the smallest coins?" and "that standard would be fine for the future"): the question line of an
# answer page uses search wording that newcomers often cannot picture, so it never blocks: a read below the pass mark is level 'floor'
# (flagged, at least 1 of 6 must say it back), provided the page and card under it have non-failing records (enforced in
# comprehension_gate.status); that the page's fact review has no critical is a manual step (NEWCOMER-WRITING.md).
ANSWER_ASK = 'answer_ask'
# Founder, Dec 25, 2026, 15:32Z (card "Which simpler scoring rule should replace the multi-round newcomer reads?", chose "Defendable test"):
# chart captions, chart alts and social/thread posts need ONE read of 6 with 0 misreads; the text must also be true and the page must back it
# (manual steps, as for the Dec 23 tweet rule). Below the usual marks that is level 'defendable': flagged, never blocks. Titles and
# finding sentences stay strict. Extends the Dec 23 'defendable' rule for posts to captions, alts and threads.
DEFENDABLE_KINDS = {'chart_caption', 'chart_alt', 'post', 'answer_part'}   # answer_part = the /questions/ list card, added Dec 25, 2026 (founder)


LEVEL_RANK = {'pass': 0, 'floor': 1, 'defendable': 2, 'borderline': 3, 'fail': 4}


def rank(r):
    """Order of a record, best first; a legacy record without a level ranks by passed."""
    return LEVEL_RANK[r.get('level') or ('pass' if r.get('passed') else 'fail')]


def level(kind, n, ok, mis):
    """'pass' (5 of 6, misreads within the kind's limit); 'floor' (posts only: 4 of 6, no misread; founder Dec 21 19:26Z, the
    best variant may go out at the floor once its outside review has no criticals); 'borderline' (other texts that are not
    titles: 4 of 6 or one misread too many; flagged to the writer, never blocks; founder Dec 21 19:07Z); 'defendable' (captions, alts, posts: 0 misreads
    with fewer than 4 of 6 saying it back; founder Dec 25 15:32Z); else 'fail'.
    Titles, subtitles and other short titles stay strict: 5 of 6 and at most one misread (founder 18:36Z)."""
    if passes(kind, n, ok, mis): return 'pass'
    if kind == ANSWER_ASK and n >= N_MIN and ok >= 1: return 'floor'   # at least one reader said it back
    if kind in DEFENDABLE_KINDS and n >= N_MIN and mis == 0 and ok <= 3: return 'defendable'   # below 4 of 6, nobody misread (Dec 25 rule)
    if n < N_MIN or ok <= 3: return 'fail'
    if kind == 'post': return 'floor' if mis == 0 else 'fail'
    if kind in SHORT_TITLE_KINDS: return 'fail'
    return 'borderline' if mis <= 1 else 'fail'


def passes(kind, n, ok, mis):
    return bool(n >= N_MIN and ok >= PASS_MIN and mis <= (MAX_MISREAD_SHORT if kind in SHORT_TITLE_KINDS or kind == ANSWER_ASK else 0))
EMPTY = {'', 'none', 'n/a', 'na', 'no', 'nothing', '-', '—', 'null', 'false'}


def _dump(obj, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, ensure_ascii=False); f.write('\n')


def batches(folder):
    return sorted(re.fullmatch(r'(batch_\d+)_items\.json', os.path.basename(f)).group(1) for f in glob.glob(os.path.join(folder, 'batch_*_items.json')))


def write_graders(folder):
    tpl = open(os.path.join(HERE, 'brief_grade.txt'), encoding='utf-8').read()
    done = []
    for b in batches(folder):
        op = os.path.join(folder, f'out_{b}.json')
        if not os.path.isfile(op): continue
        items, reads = json.load(open(os.path.join(folder, b + '_items.json'), encoding='utf-8')), json.load(open(op, encoding='utf-8'))
        by = collections.defaultdict(list)
        for r in reads: by[r.get('item')].append(r)
        blocks = []
        for it in items:
            sb = '\n'.join(f'  {r["reader"]}: {str(r.get("say_back", "")).strip()}' for r in sorted(by[it['q']], key=lambda r: str(r.get('reader'))))
            blocks.append(f'{it["q"]}  TEXT: {it["text"]}\n    INTENDED MEANING: {it["intended_meaning"]}\n  SAY-BACKS:\n{sb or "  (none)"}')
        out = os.path.join(folder, f'grade_out_{b}.json')
        open(os.path.join(folder, f'grade_{b}.txt'), 'w', encoding='utf-8').write(tpl.replace('{GRADEBLOCK}', '\n\n'.join(blocks)).replace('{OUT}', out))
        done.append(b)
    return done


def is_empty(s): return str(s or '').strip().strip('.\'"').lower() in EMPTY


def tabulate(folder, date=None):
    """-> (records {sha: {...}}, problems [str])."""
    rec, problems = {}, []
    for b in batches(folder):
        op, gp = os.path.join(folder, f'out_{b}.json'), os.path.join(folder, f'grade_out_{b}.json')
        if not os.path.isfile(op): problems.append(f'{b}: no readers\' output yet'); continue
        if not os.path.isfile(gp): problems.append(f'{b}: not graded yet (run grader, one fresh session per grade_{b}.txt)'); continue
        items = json.load(open(os.path.join(folder, b + '_items.json'), encoding='utf-8'))
        reads = collections.defaultdict(dict)
        for r in json.load(open(op, encoding='utf-8')): reads[r.get('item')][r.get('reader')] = r
        grades = collections.defaultdict(dict)
        for g in json.load(open(gp, encoding='utf-8')): grades[g.get('item')][g.get('reader')] = str(g.get('grade', '')).lower()
        for it in items:
            rs, ok, stops, mis = reads[it['q']], 0, [], 0
            for rid, r in rs.items():
                stop = not is_empty(r.get('stop_phrase'))
                if stop: stops.append(str(r['stop_phrase']).strip())
                mis += bool(r.get('would_misread'))
                ok += grades[it['q']].get(rid) == 'correct'   # founder Dec 21 17:43Z: say-back correct and no misread; a stop phrase is a flag, not a fail
            n = len(rs)
            if n == 0: problems.append(f'{it["id"]}: no reader output for {it["q"]}; not recorded'); continue
            ungraded = [rid for rid in rs if rid not in grades[it['q']]]
            if ungraded: problems.append(f'{it["id"]}: not graded for {", ".join(sorted(ungraded))}')
            rec[it['sha256']] = {'id': it['id'], 'passed': bool(passes(it.get('kind'), n, ok, mis) and not ungraded), 'kind': it.get('kind'), 'level': ('fail' if ungraded else level(it.get('kind'), n, ok, mis)), 'readers_ok': ok, 'n': n,
                                 'would_misread': mis, 'date': date or dt.date.today().isoformat(), 'stop_phrases': sorted(set(stops))}
    return rec, problems


def log_first_pass(records_path, rec, old, folder, date, dry):
    """Append this run's pass rate per content type to content/comprehension-log.json. First pass = an item id with no earlier
    record (a re-read of reworded text is a second pass). Writers read the log to see which types still miss (NEWCOMER-WRITING.md)."""
    kinds = {}
    for b in batches(folder):
        try:
            for it in json.load(open(os.path.join(folder, b + '_items.json'), encoding='utf-8')): kinds[it['sha256']] = it['kind']
        except OSError: pass
    seen = {r.get('id') for r in old.values()}
    if not any(r['id'] not in seen for r in rec.values()): return   # a re-tabulate of known items adds no first pass
    by = {}
    for h, r in rec.items():
        k = by.setdefault(kinds.get(h, '?'), {'n': 0, 'passed': 0, 'first_n': 0, 'first_passed': 0})
        k['n'] += 1; k['passed'] += r['passed']
        if r['id'] not in seen: k['first_n'] += 1; k['first_passed'] += r['passed']
    if not by: return
    path = os.path.join(os.path.dirname(records_path) or '.', 'comprehension-log.json')
    log = json.load(open(path, encoding='utf-8')) if os.path.isfile(path) else []
    log.append({'date': date or dt.date.today().isoformat(), 'by_kind': by})
    tot = lambda f: sum(v[f] for v in by.values())
    print(f'first-pass rate: {tot("first_passed")}/{tot("first_n")}; by type: ' + ', '.join(f'{k} {v["first_passed"]}/{v["first_n"]}' for k, v in sorted(by.items())))
    if not dry: _dump(log, path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    g = sub.add_parser('grader'); g.add_argument('folder')
    r = sub.add_parser('retabulate'); r.add_argument('folders', nargs='+'); r.add_argument('--records', default=os.path.join(ROOT, 'content', 'comprehension.json'))
    t = sub.add_parser('tabulate'); t.add_argument('folder'); t.add_argument('--records', default=os.path.join(ROOT, 'content', 'comprehension.json'))
    t.add_argument('--date'); t.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'grader':
        d = write_graders(a.folder)
        print(f'{len(d)} grader briefs in {a.folder}' + ('' if d else ' (no out_batch_*.json yet)'))
        return 0
    if a.cmd == 'retabulate':   # re-apply the current pass rule to reads already made (no new reading)
        allr, n = json.load(open(a.records, encoding='utf-8')), 0
        for fo in a.folders:
            rec, _ = tabulate(fo)
            for h, r in rec.items():
                if h in allr and (rank(allr[h]) != rank(r) or 'level' not in allr[h]) and not rank(r) > rank(allr[h]) and not (allr[h]['passed'] and not r['passed']): allr[h] = r; n += 1
                elif h not in allr: allr[h] = r; n += 1
        _dump(dict(sorted(allr.items())), a.records); print(f'{n} record(s) changed under the current rule')
        return 0
    rec, problems = tabulate(a.folder, a.date)
    for p in problems: print('PROBLEM ' + p)
    allr = json.load(open(a.records, encoding='utf-8')) if os.path.isfile(a.records) else {}
    if not problems: log_first_pass(a.records, rec, allr, a.folder, a.date, a.dry_run)
    for h, r in rec.items():   # a re-read never replaces a passing record with a failing or thinner one
        o = allr.get(h)
        if not (o and rank(o) < LEVEL_RANK['fail'] and (rank(r) > rank(o) or r['n'] < o['n'])): allr[h] = r
    if not a.dry_run and rec:
        os.makedirs(os.path.dirname(a.records) or '.', exist_ok=True)
        _dump(dict(sorted(allr.items())), a.records)
    ps = [r for r in rec.values() if r['level'] != 'fail']
    print(f'{len(rec)} items: {len(ps)} do not block ({sum(r["passed"] for r in rec.values())} full pass), {len(rec) - len(ps)} block' + ('' if a.dry_run else f' -> {a.records}'))
    for h, r in sorted(rec.items(), key=lambda kv: kv[1]['id']):
        if not r['passed']: print(f'  {r["level"].upper()} {r["id"]}: {r["readers_ok"]}/{r["n"]} ok; stopped at: {"; ".join(r["stop_phrases"][:4]) or "-"}')
    return 0 if not problems else 2


if __name__ == '__main__':
    sys.exit(main())
