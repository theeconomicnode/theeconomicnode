#!/usr/bin/env python3
"""Yearly dollar levels with each day's own closing price (correction of December 30, 2026).

The frozen study_f12.py took the first entry of the price list as January 3, 2009. It is January 1, 2009, so every
dollar level in data/results_f12.json used the closing price of two days earlier. This script first reads the prices two
days early, as the run did, and stops unless it gets the run's own figures for every year from 2013 to 2025. Only then
does it use the right day. It covers the study's period, January 1, 2013 to December 17, 2025, and stops unless the
daily totals hold exactly one row for each of those 4,734 UTC days.

  python3 -I code/dollar_levels.py <daily totals.csv> <price_close.json>  > data/dollar_levels_corrected.csv

Daily totals: one row per UTC day (day, blocks, W_sats = miners' pay, VB_disc + VB_held = moved value, in satoshis;
VB_disc is the 1-in-100 sample's part). They come from the full-chain scan (scan_f12_f121.py) and are not published;
repeating the scan needs a Bitcoin full node.
Prices: Bitview's daily close as a list whose entry 0 is January 1, 2009 (data/README.md names the exact file).
A day with no price or no block is left out; the count is printed for each reading. Standard library only.
"""
import csv, datetime as dt, json, os, statistics, sys

FIRST_DAY = dt.date(2009, 1, 1)                             # the day of the price list's first entry
START, END = dt.date(2013, 1, 1), dt.date(2025, 12, 17)     # the study's period, both days included
YEARS = list(range(START.year, END.year + 1))
RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'results_f12.json')


def read_days(daily):
    """{day: (blocks, miners' pay, moved value in the 1-in-100 sample, moved value in all other transactions)}, satoshis."""
    days = {}
    with open(daily) as fh:
        for r in csv.DictReader(x for x in fh if not x.startswith('#')):
            day = dt.date.fromisoformat(r['day'])
            if not START <= day <= END: continue
            if day in days: sys.exit(f'{day}: more than one row')
            blank = [c for c in ('blocks', 'W_sats', 'VB_disc', 'VB_held') if not r[c]]
            if blank: sys.exit(f'{day}: no value for {", ".join(blank)}')
            days[day] = tuple(int(r[c]) for c in ('blocks', 'W_sats', 'VB_disc', 'VB_held'))
    expected = [START + dt.timedelta(i) for i in range((END - START).days + 1)]
    missing = [d for d in expected if d not in days]
    if missing: sys.exit(f'{len(missing)} of {len(expected)} days have no row; the first is {missing[0]}')
    print(f'{len(days)} days read, one row each, {START} to {END}', file=sys.stderr)
    return days


def levels(days, prices, days_early, name):
    """{year: (median pay, median moved value, median of the sample times 100, days used)} in US dollars."""
    years, no_price, no_block = {}, 0, 0
    for day, (blocks, pay, sample, rest) in sorted(days.items()):
        k = (day - FIRST_DAY).days - days_early
        p = prices[k] if 0 <= k < len(prices) else None
        if not p: no_price += 1
        elif not blocks: no_block += 1
        else: years.setdefault(day.year, []).append((pay / 1e8 * p, (sample + rest) / 1e8 * p, sample / 1e6 * p))
    print(f'{name}: {no_price} days left out for no price, {no_block} for no block', file=sys.stderr)
    if list(years) != YEARS: sys.exit(f'{name}: got the years {list(years)}, expected {YEARS}')
    return {y: (*(statistics.median(c) for c in zip(*v)), len(v)) for y, v in years.items()}


def main(daily, price_file):
    days = read_days(daily)
    with open(price_file) as fh: prices = json.load(fh)['data']
    with open(RUN) as fh: run = json.load(fh)['dollar_levels']
    as_run = levels(days, prices, 2, 'price of two days earlier')
    for y in YEARS:
        for got, want in zip(as_run[y], (run[str(y)]['median_reward_usd_day'], run[str(y)]['median_moved_usd_day'])):
            if abs(got / want - 1) > 1e-9: sys.exit(f'{y}: {got} does not reproduce the run figure {want}')
    print(f"{len(YEARS)} years: the run's figures are reproduced with the price of two days earlier", file=sys.stderr)
    right = levels(days, prices, 0, "each day's own price")
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['year', 'days_with_price', 'miner_pay_usd_median_day', 'moved_value_usd_median_day',
                  'run_miner_pay_usd_median_day', 'run_moved_value_usd_median_day'])
    for y in YEARS:
        out.writerow([y, right[y][3], round(right[y][0]), round(right[y][1]), round(as_run[y][0]), round(as_run[y][1])])
    y = YEARS[-1]
    print(f'{y}, same days and prices: {right[y][1] / 1e9:.1f} billion dollars counting every transaction, '
          f'{right[y][2] / 1e9:.1f} billion from the 1-in-100 sample times 100', file=sys.stderr)


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
