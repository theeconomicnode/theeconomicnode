"""Exploratory reconciliation (v2): growth exponents of holders (addresses with >= 0.01 BTC, 0.01-100 BTC classes)
vs all funded addresses, realized cap and realized cap per holder, for two breakpoints (2018, 2020), and the share
of lost holder growth 'made up' under three framings. Bitview data (CC BY 4.0). Standard library only. MIT licence.
Run: python3 -I exploratory/reconcile_holders.py data/mechanism/bitview_month1.csv data/mechanism/bitview_month3_address_count_by_balance.csv
"""
import csv, datetime as dt, math, sys
G = dt.date(2009, 1, 3)
m = {r['month_end']: r for r in csv.DictReader(open(sys.argv[1]))}
rows = []
for r in csv.DictReader(open(sys.argv[2])):
    q = m[r['quarter_end']]
    hold = sum(float(v) for k, v in r.items() if k != 'quarter_end')
    rc = float(q['realized_price']) * float(q['circulating_supply'])
    if rc > 0:
        rows.append(dict(d=dt.date.fromisoformat(r['quarter_end']), H=hold, N=float(q['funded_addresses']), RC=rc, RP=float(q['realized_price'])))
def slope(w, k):
    lx = [math.log10((x['d'] - G).days) for x in w]; ly = [math.log10(x[k]) for x in w]
    n = len(lx); mx = sum(lx) / n; my = sum(ly) / n
    return sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
for a0, a1, b0, b1 in ((2011, 2019, 2020, 2026), (2011, 2017, 2018, 2026), (2012, 2019, 2020, 2026)):
    A = [x for x in rows if a0 <= x['d'].year <= a1]; B = [x for x in rows if b0 <= x['d'].year <= b1]
    for x in rows: x['V'] = x['RC'] / x['H']; x['VN'] = x['RC'] / x['N']
    for unit in ('H', 'N'):
        v = 'V' if unit == 'H' else 'VN'
        u0, u1 = slope(A, unit), slope(B, unit); c0, c1 = slope(A, 'RC'), slope(B, 'RC'); p0, p1 = slope(A, v), slope(B, v)
        lost_u = u0 - u1; lost_c = c0 - c1
        fitted = c0 / u0  # value-on-users elasticity implied by the first period
        print(f"{a0}-{a1} vs {b0}-{b1} [{'holders>=0.01' if unit == 'H' else 'all funded'}]: users {u0:.2f}->{u1:.2f}, realized cap {c0:.2f}->{c1:.2f} ({c1 / c0:.0%}), per user {p0:.2f}->{p1:.2f}; "
              f"made up: identity {(lost_u - lost_c) / lost_u:.0%}, users^2 {(2 * lost_u - lost_c) / (2 * lost_u):.0%}, users^{fitted:.2f} {(fitted * lost_u - lost_c) / (fitted * lost_u):.0%}")
