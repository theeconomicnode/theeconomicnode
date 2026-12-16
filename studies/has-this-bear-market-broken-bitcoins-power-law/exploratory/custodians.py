"""Exploratory custodian check for "Has this bear market broken Bitcoin's power law?" (v2).

Question: could coins held by US spot bitcoin funds and by Strategy Inc (the largest
listed company holder) account for the recorded value that grew after 2019 without
matching growth in addresses? EXTERNAL DATA: holdings and cost from each fund's and
company's own SEC filings (data/custodians/holdings.csv, one source link per row).
EXPLORATORY: written after the chain data were seen; not a frozen protocol.

Logic. Realized cap counts every coin at the price when it last moved. A coin bought by
a fund or company moves at that price, so the rise in realized cap it causes is at most
its purchase cost. The holders' cost basis is therefore an UPPER BOUND on how much of
today's realized cap their buying put there. We compare it with (a) the whole realized
cap and (b) the part of realized cap above the level that the address count implied by
its 2010-2019 link (log realized price on log addresses).

Standard library only. MIT licence.
Run: python3 -I exploratory/custodians.py data/mechanism/bitview_month1.csv data/custodians/holdings.csv exploratory/results/custodians.json
"""
import csv, datetime as dt, json, math, sys
from collections import defaultdict

# Not covered by the filings table: other listed companies, funds outside the US, the
# smaller US funds on dates without a row, CoinShares Bitcoin ETF. Generous allowance:
# 0.6 million BTC bought at $126,000 (about the highest monthly close; real cost is lower).
ALLOW_BTC, ALLOW_PRICE = 600_000, 126_000


def ols(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    b = sum((a - mx) * (c - my) for a, c in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
    return b, my - b * mx


def main(month_csv, hold_csv, out_path):
    rows = {r['month_end']: r for r in csv.DictReader(open(month_csv))}
    fit = [r for k, r in rows.items() if '2010-07-31' <= k <= '2019-12-31' and float(r['realized_price']) > 0]
    b, a = ols([math.log10(float(r['funded_addresses'])) for r in fit], [math.log10(float(r['realized_price'])) for r in fit])
    hold = defaultdict(lambda: dict(btc=0.0, cost=0.0, cost_complete=True, holders=[]))
    for h in csv.DictReader(open(hold_csv)):
        g = hold[h['date']]
        g['btc'] += float(h['btc']); g['holders'].append(h['holder'])
        if h['cost_usd']:
            g['cost'] += float(h['cost_usd'])
        else:
            g['cost_complete'] = False
    out = {'status': 'exploratory', 'external_data': 'SEC filings of the funds and of Strategy Inc; see data/custodians/holdings.csv',
           'address_link_2010_2019': {'slope': round(b, 3), 'intercept': round(a, 3)},
           'allowance_for_uncovered_holders': {'btc': ALLOW_BTC, 'price_usd': ALLOW_PRICE}, 'dates': []}
    for d in sorted(hold):
        r = rows[d]; g = hold[d]
        sup = float(r['circulating_supply']); R = float(r['realized_price']); N = float(r['funded_addresses'])
        rc = R * sup
        implied_rc = 10 ** (a + b * math.log10(N)) * sup
        excess = rc - implied_rc
        e = {'date': d, 'holders_covered': len(g['holders']), 'btc': round(g['btc']), 'share_of_supply_pct': round(100 * g['btc'] / sup, 2),
             'realized_cap_bn': round(rc / 1e9, 1), 'address_implied_realized_cap_bn': round(implied_rc / 1e9, 1),
             'value_above_address_level_bn': round(excess / 1e9, 1)}
        if g['cost_complete']:
            c = g['cost']
            e.update(cost_basis_bn=round(c / 1e9, 1), cost_share_of_realized_cap_pct=round(100 * c / rc, 1),
                     cost_share_of_value_above_address_level_pct=round(100 * c / excess, 1) if excess > 0 else None)
            if d == max(hold):   # allowance applies to the latest date only (uncovered holders were fewer and cheaper earlier)
                c_hi = c + ALLOW_BTC * ALLOW_PRICE
                e.update(with_allowance_cost_bn=round(c_hi / 1e9, 1),
                         with_allowance_share_of_value_above_address_level_pct=round(100 * c_hi / excess, 1))
        out['dates'].append(e)
    ds = out['dates']; y20, y21 = ds[1], ds[2]
    out['timing_2021'] = {'custodian_btc_change': y21['btc'] - y20['btc'],
                          'value_above_address_level_change_bn': round(y21['value_above_address_level_bn'] - y20['value_above_address_level_bn'], 1),
                          'custodian_cost_change_bn': round(y21['cost_basis_bn'] - y20['cost_basis_bn'], 1)}
    json.dump(out, open(out_path, 'w'), indent=1)
    print(out['timing_2021'])
    for e in out['dates']:
        print(e)


if __name__ == '__main__':
    main(*sys.argv[1:4])
