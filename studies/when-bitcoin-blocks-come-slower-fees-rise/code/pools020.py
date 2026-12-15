"""Apply the pool mapping (pools020.csv, committed BEFORE any fee result) to coinbase tags. First matching pattern wins,
case-insensitive. Empty tag -> 'untagged'; non-empty but unmatched -> 'unmatched'. Pool names stay private."""
import csv, re
def load_map(path):
    return [(re.compile(r['pattern'], re.I), r['pool']) for r in csv.DictReader(open(path))]
def pool_of(tag, M):
    if not tag: return 'untagged'
    for rx, p in M:
        if rx.search(tag): return p
    return 'unmatched'
if __name__ == '__main__':
    import collections, sys
    M = load_map('explore/p020/code/pools020.csv'); c = collections.Counter()
    for r in csv.DictReader(open('data/p020/blockstats-979892/tags.csv')): c[pool_of(r['tag'], M)] += int(r['blocks'])
    tot = sum(c.values())
    for p, n in c.most_common(25): print(f'{p:16} {n:>7} {n/tot:6.1%}')
