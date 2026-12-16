"""Exploratory mechanism checks for "Has this bear market broken Bitcoin's power law?" (v2).

Tests the two legs of the power law's proposed mechanism (Santostasi & Perrenod 2026,
Zenodo preprint v2, doi 10.5281/zenodo.19387099): addresses holding bitcoin grow as a
power of time (about t^3), and price grows as a power of that address count (about
N^1.84). Also the hash-rate step of Santostasi (2024). EXPLORATORY: written after the
data were seen, not a frozen protocol. Standard library only. MIT licence.

Input: data/mechanism/bitview_month1.csv (Bitview, CC BY 4.0, month-end values,
Jan 2009 to Nov 2026). Output: JSON to stdout or the path given.
Run: python3 -I exploratory/mechanism.py data/mechanism/bitview_month1.csv exploratory/results/mechanism.json data/mechanism/bitview_month3_address_count_by_balance.csv
"""
import csv, datetime as dt, json, math, sys

GENESIS = dt.date(2009, 1, 3)
# Santostasi & Perrenod (2026), eq. (2) and (3): log10 N = -3.591 + 3.046 log10 t ; sd of residuals 0.104 dex
PAPER_N = (-3.591, 3.046, 0.104)


def load(path):
    rows = []
    for r in csv.DictReader(open(path)):
        d = dt.date.fromisoformat(r['month_end'])
        rows.append(dict(d=d, t=(d - GENESIS).days, yr=d.year + (d.month - 0.5) / 12,
                         N=float(r['funded_addresses']), A=float(r['active_addresses_avg_1m']),
                         P=float(r['price_close']), R=float(r['realized_price']), H=float(r['hashrate_sma_1m'])))
    return rows


def ols(xs, ys):
    lx = [math.log10(v) for v in xs]; ly = [math.log10(v) for v in ys]
    n = len(lx); mx = sum(lx) / n; my = sum(ly) / n
    sxx = sum((a - mx) ** 2 for a in lx); sxy = sum((a - mx) * (b - my) for a, b in zip(lx, ly))
    b = sxy / sxx; a = my - b * mx
    res = [y - (a + b * x) for x, y in zip(lx, ly)]
    syy = sum((y - my) ** 2 for y in ly)
    sd = math.sqrt(sum(e * e for e in res) / (n - 2))
    return dict(slope=b, intercept=a, r2=1 - sum(e * e for e in res) / syy, resid_sd_dex=sd, n=n)


def sel(rows, lo=None, hi=None, need=('P',)):
    return [r for r in rows if (lo is None or r['d'] >= lo) and (hi is None or r['d'] <= hi) and all(r[k] > 0 for k in need)]


def local(rows, xk, yk, years, last):
    out = {}
    for e in range(2013, last + 1):
        w = sel(rows, dt.date(e - years + 1, 1, 1), dt.date(e, 12, 31), need=('P', 'R', xk if xk != 't' else 'P', yk))
        if len(w) >= 12:
            out[str(e)] = round(ols([r[xk] for r in w], [r[yk] for r in w])['slope'], 3)
    return out


def main(argv):
    rows = load(argv[1])
    last = rows[-1]['d'].year
    win = sel(rows, dt.date(2010, 7, 1), dt.date(2026, 2, 28), need=('P', 'R'))   # the paper's window (months with a price and a realized price)
    g = lambda xk, yk, w=win: ols([r[xk] for r in w], [r[yk] for r in w])
    out = {'source': 'Bitview month1 (CC BY 4.0), month-end; t = days since 2009-01-03', 'status': 'exploratory',
           'last_month': rows[-1]['d'].isoformat()}
    full = {'N_on_t': g('t', 'N'), 'P_on_N': g('N', 'P'), 'P_on_t': g('t', 'P'), 'R_on_N': g('N', 'R'),
            'R_on_t': g('t', 'R'), 'H_on_t': g('t', 'H'), 'P_on_H': g('H', 'P'), 'R_on_H': g('H', 'R'),
            'A_on_t': g('t', 'A'), 'P_on_A': g('A', 'P')}
    out['paper_window_fits'] = {k: {kk: round(vv, 4) if isinstance(vv, float) else vv for kk, vv in v.items()} for k, v in full.items()}
    out['composition_arithmetic'] = {'price_slope_over_address_slope': round(full['P_on_t']['slope'] / full['N_on_t']['slope'], 3),
                                     'fitted_price_on_address_slope': round(full['P_on_N']['slope'], 3),
                                     'note': 'near-identical by construction when both series are near-straight in log time'}
    out['local_slopes'] = {f'{y}y': {'addresses_on_time': local(rows, 't', 'N', y, last),
                                     'active_on_time': local(rows, 't', 'A', y, last),
                                     'price_on_time': local(rows, 't', 'P', y, last),
                                     'realized_on_time': local(rows, 't', 'R', y, last),
                                     'hash_on_time': local(rows, 't', 'H', y, last),
                                     'price_on_addresses': local(rows, 'N', 'P', y, last),
                                     'realized_on_addresses': local(rows, 'N', 'R', y, last)} for y in (2, 3, 4)}
    # the paper's own adoption line against addresses (their published coefficients; Bitview's count)
    a, b, sd = PAPER_N
    pl = []
    for r in rows:
        if r['d'].month == 12 or r['d'] == rows[-1]['d'] or r['d'] == dt.date(2026, 2, 28):
            if r['d'].year >= 2012:
                line = 10 ** (a + b * math.log10(r['t']))
                pl.append(dict(month_end=r['d'].isoformat(), addresses=int(r['N']), paper_line=round(line),
                               ratio=round(r['N'] / line, 3), dex=round(math.log10(r['N'] / line), 3),
                               in_paper_sd=round(math.log10(r['N'] / line) / sd, 2)))
    out['addresses_vs_paper_line'] = pl
    out['addresses_vs_paper_line_monthly'] = [dict(month_end=r['d'].isoformat(), addresses=int(r['N']),
                                                   paper_line=round(10 ** (a + b * math.log10(r['t']))))
                                              for r in rows if r['d'] >= dt.date(2010, 7, 1)]
    # Metcalfe leg out of sample: fit on data to the end of a year, then ratio afterwards
    oos = {}
    for fit_end in (2017, 2019):
        w = sel(rows, dt.date(2010, 7, 1), dt.date(fit_end, 12, 31), need=('P', 'R'))
        fP = ols([r['N'] for r in w], [r['P'] for r in w]); fR = ols([r['N'] for r in w], [r['R'] for r in w])
        series = []
        for r in rows:
            if r['d'] >= dt.date(2015, 1, 1):
                iP = 10 ** (fP['intercept'] + fP['slope'] * math.log10(r['N']))
                iR = 10 ** (fR['intercept'] + fR['slope'] * math.log10(r['N']))
                series.append(dict(month_end=r['d'].isoformat(), price_ratio=round(r['P'] / iP, 3), realized_ratio=round(r['R'] / iR, 3)))
        oos[f'fit_to_{fit_end}'] = dict(price_fit={k: round(v, 4) if isinstance(v, float) else v for k, v in fP.items()},
                                        realized_fit={k: round(v, 4) if isinstance(v, float) else v for k, v in fR.items()},
                                        series=series)
    out['metcalfe_out_of_sample'] = oos
    # time-origin sensitivity of the adoption exponent (t measured from genesis shifted by k days)
    tos = {}
    for k in (-365, -180, 0, 180, 365):
        w = [r for r in win if r['t'] + k > 0]
        tos[str(k)] = round(ols([r['t'] + k for r in w], [r['N'] for r in w])['slope'], 3)
    out['adoption_slope_by_time_origin_shift_days'] = tos
    # robustness: addresses holding at least 0.01 BTC (0.01 to 100 BTC classes; the classes above 100 BTC hold
    # under 20,000 addresses and are left out), quarter-end, from the second input file if given
    if len(argv) > 3:
        q = []
        for r in csv.DictReader(open(argv[3])):
            d = dt.date.fromisoformat(r['quarter_end'])
            q.append(((d - GENESIS).days, d, sum(float(v) for k, v in r.items() if k != 'quarter_end')))
        loc = {}
        for e in range(2013, q[-1][1].year + 1):
            w = [z for z in q if e - 2 <= z[1].year <= e]
            loc[str(e)] = round(ols([z[0] for z in w], [z[2] for z in w])['slope'], 3)
        wf = [z for z in q if dt.date(2010, 7, 1) <= z[1] <= dt.date(2026, 2, 28)]
        out['addresses_over_0_01_btc'] = dict(full_window_slope=round(ols([z[0] for z in wf], [z[2] for z in wf])['slope'], 3),
                                              local_3y_slopes=loc, last=dict(quarter_end=q[-1][1].isoformat(), count=int(q[-1][2])))
    # recorded (realized) value per funded address at two dates (realized cap points file next to the main input)
    import os
    rc = os.path.join(os.path.dirname(argv[1]), 'bitview_realized_cap_points.csv')
    if os.path.exists(rc):
        byd = {r['d'].isoformat(): r for r in rows}
        out['realized_value_per_address_usd'] = {r['month_end']: round(float(r['realized_cap_usd']) / byd[r['month_end']]['N'])
                                                 for r in csv.DictReader(open(rc))}
    s = json.dumps(out, indent=1)
    if len(argv) > 2 and argv[2] != '-':
        open(argv[2], 'w').write(s + '\n')
    else:
        print(s)


if __name__ == '__main__':
    main(sys.argv)
