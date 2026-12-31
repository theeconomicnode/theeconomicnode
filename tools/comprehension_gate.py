#!/usr/bin/env python3
"""Newcomer-comprehension gate (founder, Dec 21, 2026; tools/reader_sim/README.md "Newcomer comprehension gate").

Word and rule checks pass titles a newcomer cannot read. This gate asks for evidence that one could: for every short public
text of a study (chart titles, subtitles, captions, alt texts, search titles; the study's title, finding, short answer,
reader question, search title and "In 30 seconds" bullets) and, for the whole site, page ledes and glossary first lines,
content/comprehension.json must hold a PASSING record for the text's CURRENT sha256 (six simulated newcomers, at least 5
of 6 said it back correctly and none misread it (a phrase they could not picture is a fix-it flag); tools/reader_sim/short_tabulate.py writes it).
Changing a word changes the hash, so the record stops applying and the text is read again.

    python3 tools/comprehension_gate.py studies/<slug> [...]     one or more studies
    python3 tools/comprehension_gate.py --all                    every study, page ledes and glossary
    options: --warn (report as WARN, exit 0: rollout), --records <file>, --kinds a,b, --list (print every item with its status)

Exit code 1 when any item lacks a passing record (never with --warn). release_check.py runs it per study as check
"newcomer comprehension"; build.py --check runs it for the whole site as a WARN until records exist.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'reader_sim')); sys.path.insert(0, HERE)
import short_items, short_tabulate

RECORDS = os.path.join(ROOT, 'content', 'comprehension.json')


def load_records(path=None):
    try: return json.load(open(path or RECORDS, encoding='utf-8'))
    except (OSError, ValueError): return {}


OK_LEVELS = {'pass', 'floor', 'defendable', 'borderline', 'cap'}   # 'cap' = the round-cap rule, written by hand with a note (Dec 22, 2026)


def for_kind(r, kind=None):
    """The reading of these words made for this kind, when there is one beside the first (short_tabulate.merge); else the record itself."""
    return ((r or {}).get('also') or {}).get(kind) or r


def audience_ok(r, kind):
    """A text read by people who know a little Bitcoin has not been read by a newcomer; the other way round is the harder test."""
    r = for_kind(r, kind)
    prof = r.get('profile') or short_items.profile(r.get('kind'))
    return kind is None or prof != short_items.LITTLE or short_items.profile(kind) == short_items.LITTLE


def level_for(r, kind=None):
    """A record's level where the text is used. The same words can be a caption in one place and a title in another, and each kind
    has its own rule, so a reading made for another kind is judged again under the rule of the kind asked for (Dec 30, 2026). That can
    only be stricter: a text that failed where it was read does not pass somewhere else."""
    r = for_kind(r, kind)
    if not r: return 'fail'
    if kind and r.get('kind') and r['kind'] != kind:
        if level_for(r) == 'fail' or not audience_ok(r, kind) or not all(isinstance(r.get(k), int) for k in ('n', 'readers_ok', 'would_misread')): return 'fail'
        return short_tabulate.level(kind, r['n'], r['readers_ok'], r['would_misread'])
    if 'level' in r: return r['level']
    return 'pass' if r.get('passed') else 'fail'


def record_ok(r, kind=None):
    """A record lets a text through only at a known level that is not 'fail' ('floor' is for posts, 'borderline' for other non-title
    texts, 'defendable' for captions, alts and posts with 0 misreads (Dec 25, 2026); see short_tabulate.level). An unknown level
    blocks. Records made before levels existed use passed. Give the kind of the text as it is used."""
    return level_for(r, kind) in OK_LEVELS


def flagged(items, records):
    """Borderline items: they do not block, but the writer should rework them (4 of 6, or one misread more than the kind allows)."""
    return [i for i in items if level_for(records.get(i['sha256']), i['kind']) in ('borderline', 'floor', 'defendable', 'cap')]


def status(items, records):
    """-> (missing, failed, ok): items with no record for their current hash, with a failed record, and passing."""
    missing, failed, ok = [], [], []
    by_id = {i['id']: i for i in items}
    for it in items:
        r = records.get(it['sha256'])
        if r and not audience_ok(r, it['kind']): r = None   # read by the other audience: it still needs its own reading
        if r and it['kind'] == 'answer_ask' and level_for(r, 'answer_ask') == 'floor':
            # question-line floor (founder, Dec 24, 2026): below the pass mark only while the card and page under it pass
            qid = it['id'].rsplit(':', 1)[0]
            sib = [by_id.get(f'{qid}:card'), by_id.get(f'{qid}:page')]
            if not all(x and x['sha256'] in records and record_ok(records[x['sha256']], x['kind']) for x in sib):
                failed.append(it); continue
        (ok if r and record_ok(r, it['kind']) else failed if r else missing).append(it)
    return missing, failed, ok


GRANDFATHERED = os.path.join(ROOT, 'content', 'comprehension-grandfathered.json')


def load_grandfathered(path=None):
    """sha256 of texts that were open on Dec 24, 2026 (founder: the block applies to new or changed texts from then on, so the
    old backlog holds nothing up; each is removed when it passes). Only a text with exactly this wording is excused."""
    try: return set(json.load(open(path or GRANDFATHERED, encoding='utf-8')))
    except (OSError, ValueError): return set()


def blocking(items, records, grandfathered=None):
    """Items that block the build: no passing record for their current wording and not in the Dec 24 backlog list."""
    gf = load_grandfathered() if grandfathered is None else grandfathered
    missing, failed, _ = status(items, records)
    return [i for i in missing + failed if i['sha256'] not in gf]


def report(items, records, limit=8):
    """-> (problems [str], n_ok). One line per kind of problem, with examples."""
    missing, failed, ok = status(items, records)
    records = dict(records, **{i['sha256']: for_kind(records[i['sha256']], i['kind']) for i in failed}); out = []
    if failed:
        out.append(f'{len(failed)} text(s) read and not understood: ' + '; '.join(
            f'{i["id"]} ({records[i["sha256"]]["readers_ok"]}/{records[i["sha256"]]["n"]} readers ok'
            + (f', stopped at "{records[i["sha256"]]["stop_phrases"][0]}"' if records[i['sha256']].get('stop_phrases') else '') + ')' for i in failed[:limit])
            + (f' (+{len(failed) - limit} more)' if len(failed) > limit else ''))
    if missing:
        try:
            import newcomer_precheck as npc
            pp = [(i, npc.problems(i['text'], i['kind'])) for i in missing if i['kind'] not in ('glossary', 'page_lede')]   # definitions use the very words they explain
            pre = [f'{i["id"]} ({"; ".join(p)})' for i, p in pp if p]
            if pre: out.append(f'{len(pre)} unread text(s) already fail the writer pre-check (tools/newcomer_precheck.py; reader_sim/NEWCOMER-WRITING.md), fix before reading: ' + '; '.join(pre[:limit]))
        except ImportError: pass
        out.append(f'{len(missing)} text(s) with no reading for their current wording: ' + ', '.join(i['id'] for i in missing[:limit])
                   + (f' (+{len(missing) - limit} more)' if len(missing) > limit else '') + ' (python3 tools/reader_sim/short_items.py collect, then briefs; README "Newcomer comprehension gate")')
    return out, len(ok)


def check_study(d, records=None, items=None):
    """For release_check.py: (problems, n_items, n_ok) for one study folder."""
    items = short_items.study_items(d, ROOT) if items is None else items
    recs = load_records() if records is None else records
    problems, n_ok = report(items, recs)
    return problems, len(items), n_ok


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    warn = '--warn' in a; lst = '--list' in a; whole = '--all' in a
    recp = a[a.index('--records') + 1] if '--records' in a else None
    kinds = a[a.index('--kinds') + 1].split(',') if '--kinds' in a else None
    dirs = [x.rstrip('/') for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] not in ('--records', '--kinds'))]
    if not dirs and not whole: sys.exit(__doc__)
    items = short_items.collect(ROOT, strict=True) if whole else [i for d in dirs for i in short_items.study_items(d, ROOT)]
    if kinds: items = [i for i in items if i['kind'] in kinds]
    recs = load_records(recp)
    if lst:
        for i in items:
            r = recs.get(i['sha256'])
            print(f'{(level_for(r, i["kind"]).upper() if r else "none")}\t{i["kind"]}\t{i["id"]}\t{i["text"][:90]}')
    problems, n_ok = report(items, recs)
    for i in flagged(items, recs): print(f'FLAG  {level_for(recs[i["sha256"]], i["kind"])} ({recs[i["sha256"]]["readers_ok"]}/{recs[i["sha256"]]["n"]}): {i["id"]}: {i["text"][:80]}')
    lvl = 'WARN' if warn else 'FAIL'
    for p in problems: print(f'{lvl}  {p}')
    print(f'COMPREHENSION GATE: {n_ok} of {len(items)} short texts have a passing newcomer reading' + ('' if not problems else f'; {lvl} (see above)'))
    return 0 if warn or not problems else 1


if __name__ == '__main__':
    sys.exit(main())
