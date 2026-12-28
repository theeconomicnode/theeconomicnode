#!/usr/bin/env python3
"""
study006.py: frozen confirmatory analysis for study #6, "Which currencies do Bitcoin amounts round to?"
The Economic Node. Pure Python 3 standard library. Protocol: P006-protocol.md (frozen with this file).

Input: the parts written by p006_scan.py (daily histograms of output amounts, discovery-sample transactions
excluded), the daily close price file and the daily exchange-rate file (units of currency per US dollar).

  python3 -I study006.py --parts ~/btc/p006/parts --price price_close.json --fx fx_daily.json --out results006.json [--daily daily006.csv]

Estimator (the mask-aware baseline of exploration queries q006_12/13): for each round amount R in a currency
(1, 2, 2.5, 5 x 10^k), near band = within 1% of R, background = 3-5% from R on both sides, converted to US dollars
at the day's close and rate. Expected near count = background count x (usable near width / usable background width),
where widths exclude the removed zones: amounts under the 1,000-sat floor and, for currencies other than the
dollar, the dollar-lookalike zones (within 5% of a round dollar amount), which the clean pool already excludes.
Excess = observed near - expected near, summed, divided by ALL eligible outputs in the same size bins.
USD is measured on the full pool with no mask; EUR, JPY, GBP and CNY on the clean pool with the dollar mask.
"""
import argparse, bisect, collections, datetime as dt, glob, gzip, json, math, os, random

SEED, BOOT = 20261211, 10000
FLOOR = 0.001  # materiality floor for a secondary 'signature': 0.1 percentage point of all eligible outputs
START, END = dt.date(2020, 1, 1), dt.date(2026, 11, 30)
CURR = ('EUR', 'JPY', 'GBP', 'CNY')
MULTS = (1, 0.55, 0.646, 0.754, 0.886, 1.065, 1.175, 1.429, 1.679, 1.884, 2.304, 2.707, 3.181, 3.715, 4.365, 5.309, 5.991)
EDGES = (math.log10(3000), 4.0, math.log10(30000))      # size bins in log10 USD: a <$3k, b $3k-10k, c $10k-30k, d >=$30k
ROUND = sorted(m * 10 ** k for k in range(-2, 12) for m in (1, 2, 2.5, 5))
D5 = math.log10(1.05)
USD_MASK = sorted((math.log10(r) - D5, math.log10(r) + D5) for r in ROUND)
L = math.log10
NEAR, BG = L(1.01), (L(1.03), L(1.05))
PAIRS = [(L(m), (L(m) - NEAR, L(m) + NEAR), [(L(m) - BG[1], L(m) - BG[0]), (L(m) + BG[0], L(m) + BG[1])]) for m in (1, 2, 2.5, 5)]


def sbin(x):
    return 'abcd'[bisect.bisect_right(EDGES, x)]


def masked_len(a, b, floor, zones):
    if b <= a:
        return 0.0
    tot = max(0.0, min(b, floor) - a)
    a2 = max(a, floor)
    if b <= a2 or not zones:
        return tot
    i = bisect.bisect_left(zones, (a2 - 2 * D5 - 1e-12,))
    while i < len(zones) and zones[i][0] < b:
        lo, hi = zones[i]
        tot += max(0.0, min(b, hi) - max(a2, lo)); i += 1
    return tot


class Hist:
    """one day's histogram in log10 USD: bin centres x (sorted) and prefix counts."""
    def __init__(self, items, shift):
        items = sorted(items)
        self.x = [(b + 0.5) / 10000 + shift for b, _ in items]
        self.cum = [0]
        for _, n in items:
            self.cum.append(self.cum[-1] + n)

    def count(self, a, b):  # bins with centre strictly inside (a, b)
        return self.cum[bisect.bisect_left(self.x, b)] - self.cum[bisect.bisect_right(self.x, a)]


def instances(h, rate, floor, zones):
    """yield (size bin of the round point, near observed, near expected)."""
    if not h.x:
        return
    s = math.log10(rate)
    for k in range(math.floor(h.x[0] + s) - 1, math.floor(h.x[-1] + s) + 2):
        for c, nb, bgs in PAIRS:
            A, B = k + nb[0] - s, k + nb[1] - s
            wn = (B - A) - masked_len(A, B, floor, zones)
            wb, cb = 0.0, 0
            for a, b in bgs:
                a, b = k + a - s, k + b - s
                wb += (b - a) - masked_len(a, b, floor, zones); cb += h.count(a, b)
            if wb <= 1e-12 or wn <= 1e-12:
                continue
            nu = h.count(A, B)
            if nu or cb:
                yield sbin(k + c - s), nu, cb * wn / wb


def day_stats(day, pools, px, fx):
    """returns {(name, bin): [nu, ex]} and {bin: [n_all, n_clean]} for one day."""
    shift = math.log10(px) - 8
    ha, hc = Hist(pools.get('a', []), shift), Hist(pools.get('c', []), shift)
    floor = math.log10(1000 / 1e8 * px)
    out = collections.defaultdict(lambda: [0.0, 0.0]); n = collections.defaultdict(lambda: [0, 0])
    for pool, h, j in (('a', ha, 0), ('c', hc, 1)):
        for i, x in enumerate(h.x):
            n[sbin(x)][j] += h.cum[i + 1] - h.cum[i]
    for b, nu, ex in instances(ha, 1.0, floor, []):
        out[('USD', b)][0] += nu; out[('USD', b)][1] += ex
    for cur in CURR:
        r = fx.get(cur, {}).get(day)
        if not r:
            continue
        for m in MULTS:
            name = cur if m == 1 else f'{cur}_x{m}'
            for b, nu, ex in instances(hc, r * m, floor, USD_MASK):
                out[(name, b)][0] += nu; out[(name, b)][1] += ex
    return out, n


def read_parts(pattern):
    """yield (day, pools) in day order, merging days that span parts; also return tx counts."""
    files = sorted(glob.glob(os.path.join(pattern, 'part_*.json.gz')))
    open_days, txc = {}, collections.Counter()
    for f in files:
        with gzip.open(f, 'rt') as fh:
            p = json.load(fh)
        for k, v in p['tx_counts'].items():
            txc[k] += v
        for d, pools in p['days'].items():
            o = open_days.setdefault(d, {'a': collections.Counter(), 'c': collections.Counter()})
            for pool, items in pools.items():
                for b, c in items:
                    o[pool][b] += c
        if p['days']:
            lo = min(p['days'])
            for d in sorted(x for x in open_days if x < (dt.date.fromisoformat(lo) - dt.timedelta(days=2)).isoformat()):
                yield d, open_days.pop(d), None
    for d in sorted(open_days):
        yield d, open_days.pop(d), None
    yield None, None, txc


def load_price(path):
    j = json.load(open(path)); st = j.get('start', 0) or 0; d0 = dt.date(2009, 1, 1)
    return {(d0 + dt.timedelta(days=st + i)).isoformat(): v for i, v in enumerate(j['data']) if v}


def period(day):
    return 'p3' if day < '2023-01-01' else 'p4'


def excess(rows, names, bins, months=None):
    """sum over months (optionally a resampled list) of (nu - ex) for names/bins over n_all of bins."""
    num = den = 0.0
    for mo in (months if months is not None else sorted(rows)):
        r = rows[mo]
        num += sum(r['x'].get((nm, b), 0.0) for nm in names for b in bins)
        den += sum(r['n'].get(b, 0) for b in bins)
    return num / den if den else float('nan')


def pct(xs, q):
    xs = sorted(xs); i = (len(xs) - 1) * q; lo, hi = math.floor(i), math.ceil(i)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


def analyse(daily):
    """daily: {day: ({(name,bin): [nu,ex]}, {bin: [n_all,n_clean]}, has_all_rates)} -> results dict."""
    def monthly(day_filter):
        rows = {}
        for d in sorted(daily):
            if not day_filter(d):
                continue
            x, n, _ = daily[d]
            r = rows.setdefault(d[:7], {'x': collections.Counter(), 'n': collections.Counter()})
            for k, (nu, ex) in sorted(x.items()):
                r['x'][k] += nu - ex
            for b, (na, nc) in sorted(n.items()):
                r['n'][b] += na
        return rows
    rng = random.Random(SEED)
    rows = monthly(lambda d: daily[d][2])          # analysis days: all four exchange rates published
    months = sorted(rows)
    lt10k, small, big = ('a', 'b'), ('a',), ('d',)
    stats = {
        'H1': lambda ms: excess(rows, ['USD'], lt10k, ms),
        'H2': lambda ms: excess(rows, ['USD'], lt10k, ms) - sum(excess(rows, [c], lt10k, ms) for c in CURR),
        'H3': lambda ms: excess(rows, ['USD'], small, ms) - excess(rows, ['USD'], big, ms),
    }
    est = {h: f(months) for h, f in stats.items()}
    draws = {h: [] for h in stats}
    for _ in range(BOOT):
        ms = [months[rng.randrange(len(months))] for _ in months]
        for h, f in stats.items():
            draws[h].append(f(ms))
    res = {'n_months': len(months), 'n_days': sum(1 for d in daily if daily[d][2]), 'family': {}}
    pvals = {h: (sum(1 for v in draws[h] if v <= 0) + 1) / (BOOT + 1) for h in stats}
    order = sorted(pvals, key=lambda h: (pvals[h], h)); passed = {}
    stop = False
    for i, h in enumerate(order):
        thr = 0.05 / (len(order) - i)
        passed[h] = (not stop) and pvals[h] <= thr
        stop = stop or not passed[h]
    for h in stats:
        res['family'][h] = {'estimate': est[h], 'ci95': [pct(draws[h], 0.025), pct(draws[h], 0.975)], 'p_one_sided': pvals[h], 'holm_pass': passed[h]}
    res['usd_components'] = {'lt10k': est['H1'], 'under_3k': excess(rows, ['USD'], small), 'over_30k': excess(rows, ['USD'], big)}
    res['others_lt10k'] = {c: excess(rows, [c], lt10k) for c in CURR}
    # secondary, pre-registered, descriptive: each currency by period and size against its 16 matched nulls
    sec = {}
    for p in ('p3', 'p4'):
        rp = monthly(lambda d, p=p: daily[d][2] and period(d) == p)
        mp_ = sorted(rp)
        for sz, bins in (('lt10k', lt10k), ('ge10k', ('c', 'd'))):
            for c in CURR:
                e = excess(rp, [c], bins, mp_)
                nulls = [excess(rp, [f'{c}_x{m}'], bins, mp_) for m in MULTS[1:]]
                bd = sorted(excess(rp, [c], bins, [mp_[rng.randrange(len(mp_))] for _ in mp_]) for _ in range(2000))
                lo, hi = pct(bd, 0.025), pct(bd, 0.975)
                rank = sum(1 for v in nulls if v >= e)
                if c == 'EUR' and p == 'p3':
                    reading = 'not read (known estimator artefact, protocol)'
                elif lo > 0 and rank == 0 and e >= FLOOR:
                    reading = 'signature'
                else:
                    reading = 'none detected' if hi < FLOOR else 'none detected (upper bound above floor)'
                sec[f'{c}|{p}|{sz}'] = {'excess': e, 'ci95': [lo, hi], 'nulls_at_or_above': rank, 'null_range': [min(nulls), max(nulls)],
                                        'reading': reading}
            sec[f'USD|{p}|{sz}'] = {'excess': excess(rp, ['USD'], bins, mp_)}
    res['secondary'] = sec
    f = res['family']
    if f['H1']['holm_pass'] and f['H2']['holm_pass'] and f['H3']['holm_pass']:
        res['outcome'] = 'confirmed: dollar-led, concentrated in small amounts'
    elif f['H1']['holm_pass'] and f['H2']['holm_pass']:
        res['outcome'] = 'confirmed, narrower: dollar-led, size gradient not confirmed'
    elif f['H1']['holm_pass']:
        res['outcome'] = 'partial: dollar signature present, lead over other currencies not confirmed'
    else:
        res['outcome'] = 'not confirmed'
    return res


def collect(parts, price, fx, daily_csv=None):
    daily, txc = {}, None
    w = open(daily_csv, 'w') if daily_csv else None
    if w:
        w.write('day,name,bin,near,expected\n')
    for d, pools, t in read_parts(parts):
        if d is None:
            txc = t; break
        if not (START.isoformat() <= d <= END.isoformat()) or d not in price:
            continue
        pools = {p: sorted(c.items()) for p, c in pools.items()}
        x, n = day_stats(d, pools, price[d], fx)
        has_fx = all(fx.get(c, {}).get(d) for c in CURR)
        daily[d] = (dict(x), dict(n), has_fx)
        if w:
            for (nm, b), (nu, ex) in sorted(x.items()):
                w.write(f'{d},{nm},{b},{nu:.0f},{ex:.3f}\n')
    if w:
        w.close()
    return daily, txc


def main():
    ap = argparse.ArgumentParser()
    for k in ('--parts', '--price', '--fx', '--out'):
        ap.add_argument(k, required=True)
    ap.add_argument('--daily')
    o = ap.parse_args()
    price = load_price(o.price); fx = json.load(open(o.fx))
    daily, txc = collect(o.parts, price, fx, o.daily)
    res = analyse(daily)
    tx = sum(v for k, v in txc.items() if k.endswith('|tx')); stx = sum(v for k, v in txc.items() if k.endswith('|sample_tx'))
    res['transactions_read'] = tx; res['sample_transactions_excluded'] = stx
    res['sample_share'] = stx / (tx + stx) if tx + stx else None
    json.dump(res, open(o.out, 'w'), indent=1, sort_keys=True)
    print('written', o.out, res['outcome'])


if __name__ == '__main__':
    main()
