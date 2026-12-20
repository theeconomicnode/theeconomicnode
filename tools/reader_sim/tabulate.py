#!/usr/bin/env python3
"""Tabulate reader-simulation results (tools/reader_sim/README.md).

    python3 tools/reader_sim/tabulate.py <folder>

The folder holds one <version>.txt per page version (the text the readers were given) and out_<version>_<group>.json
files, each a JSON array of reader objects as the brief asks for. Prints, per version: readers, how many finished, mean
words read, how many restated the finding correctly, how many left with a belief the page did not show, and how many
reached each heading given with --reach.
"""
import argparse, collections, glob, json, os, re


def norm(s): return re.sub(r'\s+', ' ', s or '').strip().lower()


def words_before(page, quote):
    """Words of the page before the reader's last-read quote; None when the quote cannot be found."""
    q = norm(quote)[:60]
    if not q: return None
    i = page.find(q)
    if i < 0 and len(q) > 30: i = page.find(q[:30])
    return None if i < 0 else len(page[:i].split())


def load(folder):
    res = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(folder, 'out_*.json'))):
        m = re.fullmatch(r'out_(.+)_([^_]+)\.json', os.path.basename(f))
        if not m: continue
        v = m.group(1)
        page = norm(open(os.path.join(folder, v + '.txt'), encoding='utf-8').read())
        for r in json.load(open(f, encoding='utf-8')):
            r['words'] = words_before(page, r.get('last_read'))
            res[v].append(r)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('folder')
    ap.add_argument('--reach', nargs='*', default=['what this means for you', 'the strongest counterargument'],
                    help='headings (lower case) to count readers past')
    a = ap.parse_args()
    res = load(a.folder)
    print('version  readers  finished  words_read  finding_ok  wrong_belief  ' + '  '.join(f'reached "{h}"' for h in a.reach))
    for v, rs in sorted(res.items()):
        page = norm(open(os.path.join(a.folder, v + '.txt'), encoding='utf-8').read())
        w = [r['words'] for r in rs if r['words'] is not None]
        reach = []
        for h in a.reach:
            i = page.rfind(h)
            pos = len(page[:i].split()) if i >= 0 else None
            reach.append('-' if pos is None else str(sum(1 for r in rs if r.get('finished') or (r['words'] is not None and r['words'] > pos))))
        wrong = sum(1 for r in rs if r.get('wrong_belief', r.get('overreach', r.get('thinks_users_american'))) == 'yes')
        print(v, len(rs), sum(bool(r.get('finished')) for r in rs), round(sum(w) / len(w)) if w else '-',
              sum(bool(r.get('sayback_correct')) for r in rs), wrong, *reach, sep='  ')
        lost = len(rs) - len(w)
        if lost: print(f'  ({lost} reader(s) of {v}: last-read quote not found in the text; left out of words read)')
    trips = collections.Counter()
    for rs in res.values():
        for r in rs:
            if r.get('trip'): trips[norm(r['trip'])[:70]] += 1
    print('\nPhrases that cost readers most:')
    for t, n in trips.most_common(12): print(f'  {n}  {t}')


if __name__ == '__main__':
    main()
