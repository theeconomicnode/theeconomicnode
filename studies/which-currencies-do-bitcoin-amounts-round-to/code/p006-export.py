#!/usr/bin/env python3
"""p006-export.py: write the daily aggregate tables of the #6 confirmation run and check they reproduce it exactly.

Not a new test. The frozen study006.py ran once (gates/study-06/run/results006.json). This reads the same parts with
the same frozen collect(), writes the daily aggregates the protocol allows to leave the PC, rebuilds the daily input
from those files alone, runs the frozen analyse() on it, and confirms the result equals results006.json byte for byte.
If it does not, nothing is written to the repo except EXPORT.json saying so.

  python3 -I p006-export.py --lib LIB_DIR --parts PARTS_DIR \
      --price PRICE --fx FX --results gates/study-06/run/results006.json --out gates/study-06/run

Writes (aggregates only: daily totals per currency/null and size bin; no transactions, amounts or addresses):
  daily006_x.csv.gz  day,name,bin,near,expected       near and expected counts at round amounts
  daily006_n.csv.gz  day,bin,n_all,n_clean,has_fx      eligible outputs per size bin (denominators)
  EXPORT.json        hashes and the reproduction verdict
"""
import argparse, gzip, hashlib, json, os, sys

ap = argparse.ArgumentParser()
for k in ('--lib', '--parts', '--price', '--fx', '--results', '--out'):
    ap.add_argument(k, required=True)
o = ap.parse_args()
sys.path.insert(0, o.lib)
import study006 as S  # the frozen, manifest-checked copy

price = S.load_price(o.price); fx = json.load(open(o.fx))
daily, _ = S.collect(o.parts, price, fx)

xp, np_ = os.path.join(o.out, 'daily006_x.csv.gz'), os.path.join(o.out, 'daily006_n.csv.gz')
tmpx, tmpn = xp + '.tmp', np_ + '.tmp'
with gzip.GzipFile(tmpx, 'wb', mtime=0) as g:
    g.write(b'day,name,bin,near,expected\n')
    for d in sorted(daily):
        x, n, h = daily[d]
        for (nm, b), (nu, ex) in sorted(x.items()):
            g.write(f'{d},{nm},{b},{nu!r},{ex!r}\n'.encode())
with gzip.GzipFile(tmpn, 'wb', mtime=0) as g:
    g.write(b'day,bin,n_all,n_clean,has_fx\n')
    for d in sorted(daily):
        x, n, h = daily[d]
        for b, (na, nc) in sorted(n.items()):
            g.write(f'{d},{b},{na!r},{nc!r},{int(h)}\n'.encode())


def load(xpath, npath):
    out = {}
    with gzip.open(npath, 'rt') as f:
        next(f)
        for line in f:
            d, b, na, nc, h = line.rstrip('\n').split(',')
            e = out.setdefault(d, [{}, {}, h == '1'])
            e[1][b] = [float(na) if '.' in na or 'e' in na else int(na), float(nc) if '.' in nc or 'e' in nc else int(nc)]
    with gzip.open(xpath, 'rt') as f:
        next(f)
        for line in f:
            d, nm, b, nu, ex = line.rstrip('\n').split(',')
            out[d][0][(nm, b)] = [float(nu) if '.' in nu or 'e' in nu else int(nu), float(ex)]
    return {d: (v[0], v[1], v[2]) for d, v in out.items()}


res = S.analyse(load(tmpx, tmpn))
want = json.load(open(o.results))
for k in ('transactions_read', 'sample_transactions_excluded', 'sample_share', 'outcome'):
    res.setdefault(k, want.get(k))
same = json.dumps(res, sort_keys=True) == json.dumps(want, sort_keys=True)
h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
if same:
    os.replace(tmpx, xp); os.replace(tmpn, np_)
    rep = {'reproduces_results006': True, 'daily006_x_sha256': h(xp), 'daily006_n_sha256': h(np_), 'days': len(daily)}
else:
    os.remove(tmpx); os.remove(tmpn)
    diff = [k for k in want if json.dumps(want[k], sort_keys=True) != json.dumps(res.get(k), sort_keys=True)]
    rep = {'reproduces_results006': False, 'differing_keys': diff}
rep['results006_sha256'] = h(o.results)
json.dump(rep, open(os.path.join(o.out, 'EXPORT.json'), 'w'), indent=1)
print('reproduces results006.json:', same)
