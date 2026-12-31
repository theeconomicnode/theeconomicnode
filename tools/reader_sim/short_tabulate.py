#!/usr/bin/env python3
"""Grade and tabulate the newcomer-comprehension reads of short texts (README.md "Newcomer comprehension gate").

    python3 tools/reader_sim/short_tabulate.py grader <folder>
    python3 tools/reader_sim/short_tabulate.py tabulate <folder> [--records content/comprehension.json] [--date YYYY-MM-DD] [--dry-run]

<folder> holds what short_items.py briefs wrote (batch_NNN.txt, batch_NNN_items.json) and, from the readers, out_batch_NNN.json.
Code never judges a say-back. `grader` writes grade_batch_NNN.txt, a brief for a second fresh AI session that grades each
say-back correct, partly, guess or wrong against the item's intended meaning, says separately whether it shows a false belief
(misread), and writes grade_out_batch_NNN.json. `tabulate` then computes per item: a reader is OK when their say-back was graded
"correct" and is not a misread (a named stop_phrase is a flag for the writer, not a fail); the item PASSES when at least 5 of 6 readers
are OK (and at least 6 read it). The grader's misread decides (founder, Dec 30, 2026); the reader's own would_misread is kept as
reader_flags, a hint for the writer. A run with a missing, doubled or malformed answer gives NO record for the texts it touches:
run that brief again. It is never a pass and never a reason to rewrite. Folders made before Dec 30, 2026 (no run.json) keep the old
rule, where the reader's own flag counted. It merges the result into content/comprehension.json, keyed by
the sha256 of the item's exact text: {sha256: {id, passed, readers_ok, n, date, stop_phrases}}. A later edit of the text
changes the hash, so the record no longer applies and tools/comprehension_gate.py asks for a new reading.
"""
import argparse, collections, datetime as dt, glob, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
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


LEVEL_RANK = {'pass': 0, 'floor': 1, 'defendable': 2, 'borderline': 3, 'cap': 3, 'fail': 4}


def rank(r):
    """Order of a record, best first; a legacy record without a level ranks by passed."""
    return LEVEL_RANK.get(r.get('level') or ('pass' if r.get('passed') else 'fail'), LEVEL_RANK['fail'])   # an unknown level counts as a fail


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


GRADES = {'correct', 'partly', 'guess', 'wrong'}


def _run(folder):
    """run.json, written by short_items.briefs from Dec 30, 2026; {} for an older folder."""
    p = os.path.join(folder, 'run.json')
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}


def _sha_file(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def _rows(path, items, readers, check):
    """-> ({q: {reader: row}}, {q: [what is wrong]}, [what is wrong with the whole file]). Exactly one valid row per text and reader."""
    try: data = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError) as e: return {}, {}, [f'{os.path.basename(path)} cannot be read ({e.__class__.__name__})']
    if not isinstance(data, list) or not all(isinstance(r, dict) for r in data): return {}, {}, [f'{os.path.basename(path)} is not a list of answers']
    qs = {it['q'] for it in items}; got, bad, whole = collections.defaultdict(dict), collections.defaultdict(list), []
    for r in data:
        q, rid = r.get('item'), r.get('reader')
        if not isinstance(q, str) or not isinstance(rid, str) or q not in qs or rid not in readers: whole.append(f'an answer for {q!r}, {rid!r}, which this brief did not ask for'); continue
        if rid in got[q]: bad[q].append(f'{rid} answered twice')
        got[q][rid] = r
        why = check(r)
        if why: bad[q].append(f'{rid}: {why}')
    for q in qs:
        gone = [x for x in readers if x not in got[q]]
        if gone: bad[q].append('no answer from ' + ', '.join(gone))
    return got, bad, whole


def _bad_read(r):
    if not isinstance(r.get('say_back'), str) or not r['say_back'].strip(): return 'no say_back'
    if r.get('stop_phrase') is not None and not isinstance(r['stop_phrase'], str): return 'stop_phrase is not text'
    for k in ('guessed', 'would_misread'):
        if not isinstance(r.get(k), bool): return f'{k} is not true or false'


def _bad_grade(g):
    if g.get('grade') not in GRADES: return f'unknown grade {g.get("grade")!r}'
    if not isinstance(g.get('misread'), bool): return 'misread is not true or false'
    if g['misread'] and is_empty(g.get('misread_words')): return 'misread without the words that show it'


def _items_ok(items):
    """The items file still holds the texts the readers saw: one Q number each, and every text matches its hash."""
    return len({it.get('q') for it in items}) == len(items) and all(hashlib.sha256(it['text'].encode('utf-8')).hexdigest() == it['sha256'] for it in items)


def write_graders(folder):
    run = _run(folder)
    tpl = open(os.path.join(HERE, 'brief_grade.txt'), encoding='utf-8').read()
    done = []
    for b in batches(folder):
        op = os.path.join(folder, f'out_{b}.json')
        if not os.path.isfile(op): continue
        items = json.load(open(os.path.join(folder, b + '_items.json'), encoding='utf-8'))
        if run:
            _got, bad, whole = _rows(op, items, run['readers'], _bad_read)
            if bad or whole or not _items_ok(items):
                print(f'RUN AGAIN {b}: ' + '; '.join(whole[:2] + [f'{q} {w}' for q, ws in sorted(bad.items()) for w in ws][:3]) + ('' if _items_ok(items) else ' the items file was changed'))
                continue   # a broken run is read again before any grading
            now, old_grades = _sha_file(op), os.path.join(folder, f'grade_out_{b}.json')
            if os.path.isfile(old_grades) and run['graded_reads'].get(b) != now: os.replace(old_grades, old_grades + '.stale')   # grades of other answers never count for these
            run['graded_reads'][b] = now; _dump(run, os.path.join(folder, 'run.json'))
        reads = json.load(open(op, encoding='utf-8'))
        by = collections.defaultdict(list)
        for r in reads: by[r.get('item')].append(r)
        blocks = []
        for it in items:
            sb = '\n'.join(f'  {r["reader"]}{" (guess)" if r.get("guessed") is True else ""}: {str(r.get("say_back", "")).strip()}' for r in sorted(by[it['q']], key=lambda r: str(r.get('reader'))))
            blocks.append(f'{it["q"]}  TEXT: {it["text"]}\n    INTENDED MEANING: {it["intended_meaning"]}\n  SAY-BACKS:\n{sb or "  (none)"}')
        out = os.path.join(folder, f'grade_out_{b}.json')
        open(os.path.join(folder, f'grade_{b}.txt'), 'w', encoding='utf-8').write(tpl.replace('{GRADEBLOCK}', '\n\n'.join(blocks)).replace('{OUT}', out))
        done.append(b)
    return done


def _ok_terms():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'approved-words.json')
    try: ws = json.load(open(p, encoding='utf-8')).get('words', [])
    except OSError: return set()
    return {x.lower() for w in ws for x in [w['word']] + w.get('also', [])}


def is_empty(s): return str(s or '').strip().strip('.\'"').lower() in EMPTY or str(s or '').strip().strip('.\'"').lower() in _ok_terms()


def tabulate(folder, date=None):
    """-> (records {sha: {...}}, problems [str])."""
    rec, problems, run = {}, [], _run(folder)
    if run: return _tabulate_strict(folder, run, date)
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


def _tabulate_strict(folder, run, date):
    """The Dec 30, 2026 rule: the grader decides what is a misread, and a text with any missing or malformed answer gets no record."""
    rec, problems, readers = {}, [], run['readers']
    for b in batches(folder):
        op, gp = os.path.join(folder, f'out_{b}.json'), os.path.join(folder, f'grade_out_{b}.json')
        if not os.path.isfile(op): problems.append(f'{b}: no readers\' output yet'); continue
        if not os.path.isfile(gp): problems.append(f'{b}: not graded yet (run grader, one fresh session per grade_{b}.txt)'); continue
        items = json.load(open(os.path.join(folder, b + '_items.json'), encoding='utf-8'))
        if not _items_ok(items): problems.append(f'{b}: the items file no longer matches the texts that were read; run it again'); continue
        if run.get('graded_reads', {}).get(b) != _sha_file(op): problems.append(f'{b}: the answers changed after the grading brief was written; run grader and grade again'); continue
        reads, bad_r, whole_r = _rows(op, items, readers, _bad_read); grades, bad_g, whole_g = _rows(gp, items, readers, _bad_grade)
        if whole_r: problems.append(f'{b}: {whole_r[0]}; run the readers again'); continue
        if whole_g: problems.append(f'{b}: {whole_g[0]}; run the grading again'); continue
        for it in items:
            q = it['q']
            if bad_r.get(q): problems.append(f'{it["id"]}: {"; ".join(bad_r[q][:3])}; run the readers again (not a fail, no rewrite)'); continue
            if bad_g.get(q): problems.append(f'{it["id"]}: {"; ".join(bad_g[q][:3])}; run the grading again (not a fail, no rewrite)'); continue
            rs, gs = reads[q], grades[q]; n = len(readers)
            ok = sum(g['grade'] == 'correct' and not g['misread'] for g in gs.values()); mis = sum(g['misread'] for g in gs.values())
            lv = level(it.get('kind'), n, ok, mis)
            one = {'id': it['id'], 'passed': lv == 'pass', 'kind': it.get('kind'), 'profile': it.get('profile'), 'level': lv, 'readers_ok': ok, 'n': n,
                                 'would_misread': mis, 'reader_flags': sum(r['would_misread'] for r in rs.values()), 'rule': run['rule'],
                                 'date': date or dt.date.today().isoformat(),
                                 'stop_phrases': sorted({str(r['stop_phrase']).strip() for r in rs.values() if not is_empty(r.get('stop_phrase'))})}
            if mis: one['misread_words'] = [str(gs[x]['misread_words']).strip() for x in readers if gs[x]['misread']]
            rec[it['sha256']] = merge(rec.get(it['sha256']), one)
    return rec, problems


def readings(r):
    """A record and the readings of the same words as another kind, one by one."""
    return [{k: v for k, v in r.items() if k != 'also'}] + list((r.get('also') or {}).values())


def merge(o, r):
    """The record to keep when a new reading r arrives for words that already have a record o. A re-read never replaces a passing
    record with a failing or thinner one. The same words can be used as two kinds, each with its own rule and readers: a reading for
    another kind is kept beside the first one, under also[kind], so neither ever costs the other its result."""
    import comprehension_gate as cg
    if not o: return r
    also, kind = o.get('also') or {}, r.get('kind')
    better = lambda old: not (rank(old) < LEVEL_RANK['fail'] and (rank(r) > rank(old) or r['n'] < old['n']))
    if not kind or not o.get('kind') or o['kind'] == kind: return dict(r, **({'also': also} if also else {})) if better(o) else o
    if kind in also: return dict(o, also=dict(also, **{kind: r})) if better(also[kind]) else o
    lv = cg.level_for(o, kind)
    if LEVEL_RANK.get(lv, 4) < LEVEL_RANK['fail'] and LEVEL_RANK[lv] <= rank(r): return o   # the first reading already covers this use as well
    return dict(o, also=dict(also, **{kind: r}))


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
                if h in allr and (r.get('rule') or allr[h].get('also')):   # new-rule readings, one or several kinds
                    was = allr[h]
                    for x in readings(r): allr[h] = merge(allr[h], x)
                    n += allr[h] != was
                elif h in allr and (rank(allr[h]) != rank(r) or 'level' not in allr[h]) and not rank(r) > rank(allr[h]) and not (allr[h]['passed'] and not r['passed']): allr[h] = r; n += 1
                elif h not in allr: allr[h] = r; n += 1
        _dump(dict(sorted(allr.items())), a.records); print(f'{n} record(s) changed under the current rule')
        return 0
    rec, problems = tabulate(a.folder, a.date)
    for p in problems: print('RUN AGAIN ' + p)
    allr = json.load(open(a.records, encoding='utf-8')) if os.path.isfile(a.records) else {}
    if not problems: log_first_pass(a.records, rec, allr, a.folder, a.date, a.dry_run)
    for h, r in rec.items():   # a re-read never replaces a passing record with a failing or thinner one
        for x in readings(r): allr[h] = merge(allr.get(h), x)
    if not a.dry_run and rec:
        os.makedirs(os.path.dirname(a.records) or '.', exist_ok=True)
        _dump(dict(sorted(allr.items())), a.records)
    ps = [r for r in rec.values() if r['level'] != 'fail']
    print(f'{len(rec)} items: {len(ps)} do not block ({sum(r["passed"] for r in rec.values())} full pass), {len(rec) - len(ps)} block' + ('' if a.dry_run else f' -> {a.records}'))
    for r in sorted((x for r in rec.values() for x in readings(r)), key=lambda x: x['id']):
        if not r['passed']: print(f'  {r["level"].upper()} {r["id"]}: {r["readers_ok"]}/{r["n"]} ok; stopped at: {"; ".join(r["stop_phrases"][:4]) or "-"}')
    return 0 if not problems else 2


if __name__ == '__main__':
    sys.exit(main())
