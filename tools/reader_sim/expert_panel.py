#!/usr/bin/env python3
"""The expert panel of the reader simulation (tools/reader_sim/README.md, "Expert panel").

    python3 tools/reader_sim/expert_panel.py briefs <page.txt> <folder> [--study LABEL]
    python3 tools/reader_sim/expert_panel.py tabulate <folder>

briefs writes one filled brief per expert (brief_<label>_<E#>.txt) into the folder; each goes to one fresh AI session,
which writes out_<label>_<E#>.json there. tabulate prints what was found, what did not reconcile and where they left,
and exits 1 when something blocks the preview: a figure an expert could not reconcile, or a hunt item not found; or when a read is
missing or incomplete, which means that brief is run again, not that the page is rewritten.
"""
import argparse, collections, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from personas import EXPERTS

HERE = os.path.dirname(os.path.abspath(__file__))
ITEMS = ['method or estimator', 'sample size and data window', 'headline number with its uncertainty interval',
         'what was fixed before looking at the data', 'limits and alternative explanations', 'data and code to reproduce',
         'how to cite and who is responsible']


def briefs(page, folder, study):
    tmpl = open(os.path.join(HERE, 'brief_expert.txt'), encoding='utf-8').read()
    os.makedirs(folder, exist_ok=True)
    made = []
    for eid, (who, how) in EXPERTS.items():
        out = os.path.join(folder, f'out_{study}_{eid}.json')
        text = (tmpl.replace('{READER}', who).replace('{ARRIVE}', how).replace('{EID}', eid).replace('{SID}', study)
                .replace('{PAGE}', os.path.abspath(page)).replace('{OUT}', os.path.abspath(out)))
        f = os.path.join(folder, f'brief_{study}_{eid}.txt')
        open(f, 'w', encoding='utf-8').write(text); made.append(f)
    return made


def load(folder):
    res = []
    for f in sorted(glob.glob(os.path.join(folder, 'out_*.json'))):
        try: r = json.load(open(f, encoding='utf-8'))
        except ValueError as e: print(f'unreadable {os.path.basename(f)}: {e}'); continue
        if not isinstance(r, dict) or not {'expert', 'study'} & set(r): continue   # another tool's file
        why = incomplete(r)
        if why: print(f'incomplete {os.path.basename(f)}: {why}'); continue   # missing() then asks for that brief again
        res.append(r)
    return res


def _item(h): return ' '.join(str((h or {}).get('item', '') if isinstance(h, dict) else '').lower().split())


def hunt_for(r, name):
    """The one hunt entry for a basic item, or None. The brief may add a word in brackets after the name."""
    hits = [h for h in r.get('hunt') or [] if _item(h).startswith(name.lower())]
    return hits[0] if len(hits) == 1 else None


def incomplete(r):
    """What is missing from one expert's answer, or ''. An unanswered part is never read as "nothing wrong here"."""
    if not isinstance(r.get('hunt'), list): return 'no hunt block'
    for name in ITEMS:
        h = hunt_for(r, name)
        if h is None: return f'no single answer for "{name}"'
        if h.get('found') not in ('yes', 'partly', 'no'): return f'"{name}" has no valid "found"'
    nc = r.get('number_checks')
    if not isinstance(nc, list) or not nc: return 'no figure was checked'
    if not all(isinstance(n, dict) and n.get('figure') and isinstance(n.get('reconciled'), bool) for n in nc): return 'a figure check without a figure or a true/false answer'
    if (r.get('first_90_seconds') or {}).get('verdict') not in ('stay', 'leave'): return 'no first_90_seconds verdict'
    for k in ('trust', 'leave_point'):
        if not isinstance(r.get(k), dict) or not r[k]: return f'no {k} block'
    return ''


def blockers(res):
    """What blocks a preview: (study, expert, kind, detail) for each unreconciled figure and each hunt item not found."""
    out = []
    for r in res:
        for n in r.get('number_checks') or []:
            if n.get('reconciled') is not True: out.append((r.get('study'), r.get('expert'), 'figure', f'{str(n.get("figure"))[:80]}: {n.get("note", "")}'))
        for h in r.get('hunt') or []:
            if h.get('found') == 'no': out.append((r.get('study'), r.get('expert'), 'not found', str(h.get('item'))))
    return out


def missing(folder, res):
    """Reads that are owed but not there: every brief in the folder needs a parsed result, and every study that has
    one result needs all five experts."""
    have = {(str(r.get('study')), str(r.get('expert'))) for r in res}
    want = set()
    for f in glob.glob(os.path.join(folder, 'brief_*_E?.txt')):
        study, eid = os.path.basename(f)[len('brief_'):-len('.txt')].rsplit('_', 1)
        want.add((study, eid))
    want |= {(s, e) for s, _ in have for e in EXPERTS}
    return sorted(want - have)


def tabulate(folder):
    res = load(folder)
    if not res: print('no complete expert results (out_<study>_<E#>.json) in ' + folder); return 2
    gone = missing(folder, res)
    print(f'{len(res)} expert read(s)')
    stay = sum(1 for r in res if (r.get('first_90_seconds') or {}).get('verdict') == 'stay')
    print(f'stayed after 90 seconds: {stay} of {len(res)}')
    print('trust (1 to 5): ' + ', '.join(f'{k}: {v}' for k, v in sorted(collections.Counter((r.get('trust') or {}).get('score_1_to_5') for r in res).items(), key=str)))
    for name in ITEMS:
        c = collections.Counter(); e = collections.Counter()
        for r in res:
            h = hunt_for(r, name); c[h['found']] += 1; e[h.get('effort')] += 1
        print(f'  {name}: ' + ', '.join(f'{k} {v}' for k, v in c.most_common()) + ' | ' + ', '.join(f'{k} {v}' for k, v in e.most_common()))
    print('where they left:')
    for r in res:
        lp = r.get('leave_point') or {}
        print(f'  {r.get("study")} {r.get("expert")}: {str(lp.get("last_read"))[:70]} ({lp.get("reason")})')
    bl = blockers(res)
    print(f'\nBLOCKS THE PREVIEW: {len(bl) + len(gone)}' + ('' if bl or gone else ' (five reads per study, every figure reconciled, every item found)'))
    for s, e in gone: print(f'  {s} {e} read missing, unreadable or incomplete: run that brief again')
    for s, e, kind, detail in bl: print(f'  {s} {e} {kind}: {detail}')
    return 1 if bl or gone else 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('briefs'); b.add_argument('page'); b.add_argument('folder'); b.add_argument('--study', default='study')
    t = sub.add_parser('tabulate'); t.add_argument('folder')
    a = ap.parse_args()
    if a.cmd == 'briefs':
        for f in briefs(a.page, a.folder, a.study): print(f)
    else:
        sys.exit(tabulate(a.folder))
