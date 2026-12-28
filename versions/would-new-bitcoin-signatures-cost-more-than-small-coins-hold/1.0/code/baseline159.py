"""Derived (not frozen) own-type baseline for study #159, written after the outside reviews.
Reads data/utxo_hist_A.csv and data/results159.json and imports the frozen helpers of code/study159.py read-only.
Writes data/own-type-baseline.json (two schemes, four fee rates) and data/own-type-baseline-all-schemes.json (all six new schemes at 5 sat/vB,
for all coins and for coins in bands above 1,000 sats, shares of that group). Never edits results159.json.
    python3 -I code/baseline159.py [<output folder>]          default: data/ (so a rerun replaces the published files; give another folder to compare)
The own-type baseline prices each coin at its own current output type (frozen assumed layouts), instead of every coin as Taproot."""
import sys, json, collections, os
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
sys.path.insert(0, HERE)
import study159 as S
OUT = sys.argv[1] if len(sys.argv) > 1 else DATA
rows = S.load(os.path.join(DATA, 'utxo_hist_A.csv'), 'type')
N = sum(r[3] for r in rows); V = sum(r[4] for r in rows)
frozen = json.load(open(os.path.join(DATA, 'results159.json')))['snapshot_A']
assert N == frozen['coins'] and V == frozen['sats']
bytype = collections.Counter()
for r in rows: bytype[r[0]] += r[3]
out = {'coins': N, 'sats': V, 'coins_by_type': dict(bytype), 'rates': {}}
for fee in S.FEES:
    def share(cost_of):
        n = sum(r[3] * S.frac_below(r[1], r[2], cost_of(r)) for r in rows)
        v = sum(S.value_below(r[1], r[2], r[3], r[4], cost_of(r)) for r in rows)
        return n / N, v / V
    own = share(lambda r: S.CURRENT_VB.get(r[0], S.OTHER_VB) * fee)
    tap = share(lambda r: S.TAPROOT_VB * fee)
    res = {'own_type_dust': own, 'taproot_dust': tap, 'schemes': {}}
    for k in ('shrincs_stateful_548B', 'mldsa44'):
        sc = share(lambda r, k=k: S.SCHEMES[k] * fee)
        res['schemes'][k] = {'total': sc, 'newly_vs_own': (sc[0] - own[0], sc[1] - own[1]), 'newly_vs_taproot': (sc[0] - tap[0], sc[1] - tap[1])}
    out['rates'][str(fee)] = res
os.makedirs(OUT, exist_ok=True)
json.dump(out, open(os.path.join(OUT, 'own-type-baseline.json'), 'w'), indent=1)
allk = {}
_up = [r for r in rows if r[2] > 1000 and r[1] > 0]
for label, rs, dn, dv in (('all', rows, N, V), ('1000up', _up, sum(r[3] for r in _up), sum(r[4] for r in _up))):
    sh = lambda f, rs=rs, dn=dn, dv=dv: (sum(r[3] * S.frac_below(r[1], r[2], f(r)) for r in rs) / dn, sum(S.value_below(r[1], r[2], r[3], r[4], f(r)) for r in rs) / dv)
    own = sh(lambda r: S.CURRENT_VB.get(r[0], S.OTHER_VB) * 5)
    for k in S.SCHEMES:
        if k == 'taproot': continue
        sc = sh(lambda r, k=k: S.SCHEMES[k] * 5)
        allk[f'{label}|{k}'] = {'newly_own_coins': sc[0] - own[0], 'newly_own_value': sc[1] - own[1], 'total_coins': sc[0], 'total_value': sc[1], 'own_coins': own[0]}
json.dump(allk, open(os.path.join(OUT, 'own-type-baseline-all-schemes.json'), 'w'), indent=1)
print(json.dumps(out['coins_by_type']))
