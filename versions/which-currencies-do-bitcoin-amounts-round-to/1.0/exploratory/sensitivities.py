#!/usr/bin/env python3
"""Exploratory checks added after the #6 confirmation run (outside review round 1, December 11, 2026).

    python3 -I exploratory/sensitivities.py [--fx FX_DAILY_JSON]

None of these can change the research outcome, which comes from the frozen analyse() in code/study006.py run once.
Reads data/daily006_*.csv (via code/rebuild.py) and exploratory/price_close.json (Bitview daily close, CC BY 4.0).
Writes exploratory/results/:
  1_tail_counts.json          bootstrap draws <= 0 for H1-H3 (the published p adds one to numerator and denominator)
  2_no_weekends.json          H1-H3 rerun by the frozen analyse() on Monday-Friday days only (and, with --fx, only
                              days on which the four ECB rates were newly published, i.e. not carried forward)
  3_month_block_bootstrap.json  95% intervals for H1-H3 with moving blocks of 3 and 6 consecutive months
  4_usd_bins.csv              dollar near-minus-expected counts and eligible outputs by size bin, and each bin's share
                              of the total dollar excess
  5_btc_round_days.csv        the bitcoin-round index G for every day (rule below) and 5_btc_round_days.json estimates
Standard library only.

Bitcoin-round index, fixed in the red-team pass of December 11, 2026 (before this script): for the 20 bitcoin amounts
a = {1, 2, 2.5, 5} x 10^k BTC, k = -3..1, at the day's close P, G = (1/20) * sum_a ( [dist(a*P) <= log10 1.01]
- 0.5 * [log10 1.03 <= dist(a*P) <= log10 1.05] ), where dist(v) is the distance in log10 from v to the nearest
round dollar amount {1, 2, 2.5, 5} x 10^j. Days with G > 0 are days on which common bitcoin amounts land on round
dollar amounts more often than on the background bands.
"""
import argparse, collections, csv, datetime as dt, json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'code'))
sys.dont_write_bytecode = True
import rebuild as R  # noqa: E402
import study006 as S  # noqa: E402

OUT = os.path.join(HERE, 'results')
LT, SMALL, BIG = ('a', 'b'), ('a',), ('d',)


def monthly(daily, keep):
    rows = {}
    for d in sorted(daily):
        if not (daily[d][2] and keep(d)):
            continue
        x, n, _ = daily[d]
        r = rows.setdefault(d[:7], {'x': collections.Counter(), 'n': collections.Counter()})
        for k, (nu, ex) in sorted(x.items()):
            r['x'][k] += nu - ex
        for b, (na, nc) in sorted(n.items()):
            r['n'][b] += na
    return rows


def stats(rows, ms):
    e = lambda c, b: S.excess(rows, [c], b, ms)
    return {'H1': e('USD', LT), 'H2': e('USD', LT) - sum(e(c, LT) for c in S.CURR), 'H3': e('USD', SMALL) - e('USD', BIG)}


def g_index(p):
    grid = [m * 10 ** k for k in range(-3, 2) for m in (1, 2, 2.5, 5)]
    def dist(v):
        lv = math.log10(v); j = math.floor(lv)
        return min(abs(lv - math.log10(m * 10 ** jj)) for jj in (j - 1, j, j + 1) for m in (1, 2, 2.5, 5))
    a, b, c = math.log10(1.01), math.log10(1.03), math.log10(1.05)
    return sum((dist(x * p) <= a) - 0.5 * (b <= dist(x * p) <= c) for x in grid) / 20


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--fx'); o = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    daily = R.load()
    res = S.analyse(daily)
    rng = random.Random(S.SEED)
    rows = monthly(daily, lambda d: True); months = sorted(rows)
    # 1 tail counts, replaying the frozen draws
    draws = {h: [] for h in ('H1', 'H2', 'H3')}
    for _ in range(S.BOOT):
        ms = [months[rng.randrange(len(months))] for _ in months]
        for h, v in stats(rows, ms).items():
            draws[h].append(v)
    tails = {h: {'draws': S.BOOT, 'draws_at_or_below_zero': sum(1 for v in draws[h] if v <= 0),
                 'published_p': res['family'][h]['p_one_sided']} for h in draws}
    json.dump(tails, open(os.path.join(OUT, '1_tail_counts.json'), 'w'), indent=1)
    # 2 no weekends
    wd = lambda d: dt.date.fromisoformat(d).weekday() < 5
    out2 = {}
    sub = {d: v for d, v in daily.items() if wd(d)}
    r2 = S.analyse(sub)
    out2['weekdays'] = {'days': r2['n_days'], **{h: {k: r2['family'][h][k] for k in ('estimate', 'ci95', 'p_one_sided', 'holm_pass')} for h in r2['family']}, 'outcome': r2['outcome']}
    if o.fx:
        fx = json.load(open(o.fx)); cs = ('EUR', 'JPY', 'GBP', 'CNY')
        prev = lambda d: (dt.date.fromisoformat(d) - dt.timedelta(days=1)).isoformat()
        pub = lambda d: wd(d) and any(fx[c].get(d) != fx[c].get(prev(d)) for c in cs)
        sub = {d: v for d, v in daily.items() if pub(d)}
        r3 = S.analyse(sub)
        out2['published_rate_days'] = {'days': r3['n_days'], **{h: {k: r3['family'][h][k] for k in ('estimate', 'ci95', 'p_one_sided', 'holm_pass')} for h in r3['family']}, 'outcome': r3['outcome']}
    out2['all_days_published_run'] = {'days': res['n_days'], **{h: res['family'][h]['estimate'] for h in res['family']}}
    json.dump(out2, open(os.path.join(OUT, '2_no_weekends.json'), 'w'), indent=1)
    # 3 moving-block bootstrap over consecutive months
    out3 = {}
    for L in (3, 6):
        rng = random.Random(S.SEED + L); n = len(months); dr = {h: [] for h in draws}
        for _ in range(S.BOOT):
            ms = []
            while len(ms) < n:
                s = rng.randrange(n - L + 1); ms.extend(months[s:s + L])
            for h, v in stats(rows, ms[:n]).items():
                dr[h].append(v)
        out3[f'block_{L}_months'] = {h: {'ci95': [S.pct(dr[h], .025), S.pct(dr[h], .975)], 'draws_at_or_below_zero': sum(1 for v in dr[h] if v <= 0)} for h in dr}
    json.dump(out3, open(os.path.join(OUT, '3_month_block_bootstrap.json'), 'w'), indent=1)
    # 4 dollar bins
    tot = {b: [0.0, 0] for b, _ in R.BINS}
    for mo in months:
        for b, _ in R.BINS:
            tot[b][0] += rows[mo]['x'].get(('USD', b), 0.0); tot[b][1] += rows[mo]['n'].get(b, 0)
    allx = sum(v[0] for v in tot.values())
    with open(os.path.join(OUT, '4_usd_bins.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['bin', 'label', 'near_minus_expected', 'eligible_outputs', 'excess_pct', 'share_of_total_usd_excess_pct'])
        for b, lab in R.BINS:
            w.writerow([b, lab, f'{tot[b][0]:.1f}', tot[b][1], f'{100 * tot[b][0] / tot[b][1]:.4f}', f'{100 * tot[b][0] / allx:.2f}'])
    # 5 bitcoin-round days
    px = S.load_price(os.path.join(HERE, 'price_close.json'))
    G = {d: g_index(px[d]) for d in sorted(daily) if d in px}
    with open(os.path.join(OUT, '5_btc_round_days.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['day', 'close_usd', 'G'])
        for d in sorted(G):
            w.writerow([d, px[d], f'{G[d]:.4f}'])
    keep0 = lambda d: G.get(d, 0) <= 0
    est = lambda keep: {'days': sum(1 for d in daily if daily[d][2] and keep(d)),
                        'usd_under_10k': R.share(daily, ['USD'], LT, keep), 'usd_under_3k': R.share(daily, ['USD'], SMALL, keep),
                        'usd_30k_plus': R.share(daily, ['USD'], BIG, keep), 'eur_under_10k': R.share(daily, ['EUR'], LT, keep)}
    out5 = {'all_days': est(lambda d: True), 'G_le_0': est(keep0), 'G_gt_0': est(lambda d: not keep0(d))}
    # month bootstrap interval for USD 30k+ on the G<=0 days
    r0 = monthly(daily, keep0); m0 = sorted(r0); rng = random.Random(S.SEED)
    bd = sorted(S.excess(r0, ['USD'], BIG, [m0[rng.randrange(len(m0))] for _ in m0]) for _ in range(2000))
    out5['G_le_0']['usd_30k_plus_ci95'] = [S.pct(bd, .025), S.pct(bd, .975)]
    json.dump(out5, open(os.path.join(OUT, '5_btc_round_days.json'), 'w'), indent=1)
    print(json.dumps({'tails': tails, 'no_weekends': out2, 'blocks': out3, 'btc_round': out5}, indent=1))


if __name__ == '__main__':
    main()
