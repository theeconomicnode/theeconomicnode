#!/usr/bin/env python3
"""F72 complete analysis (protocol text: protocols/pf72/PF72-protocol.md). Standard library only, no chain read.
"Transactions" here always means non-coinbase transactions: every transaction except the first, new-coin one in its block.
Primary first; every sensitivity and table is run alone and an undefined value is recorded as an error, never a crash.

  python3 -I tools/pF72/study_f72.py --blocks blocks.csv.gz --node DIR --out DIR
"""
import argparse, bisect, csv, datetime as dt, gzip, json, os, statistics

D0, D1 = dt.date(2009, 1, 3), dt.date(2010, 12, 31)
LAST_HEIGHT = 100409
END_TS = int(dt.datetime(2011, 1, 1, tzinfo=dt.timezone.utc).timestamp())
W2_START, W2_ALT, W3_START = dt.date(2009, 10, 5), dt.date(2009, 10, 12), dt.date(2010, 5, 22)
BACK, FLOOR, BAR_C, BAR_R, MIN_WINDOW = 28, 100, 0.5, 2.0, 100
APR18 = dt.date(2010, 4, 18)


class Undefined(Exception):
    pass


def ratio(a, b, what):
    if not b: raise Undefined(f'{what}: denominator is 0')
    return a / b


def calendar(d0=D0, d1=D1):
    return [d0 + dt.timedelta(i) for i in range((d1 - d0).days + 1)]


def load_blocks(path):
    """rows (time, transactions) for heights 1..LAST_HEIGHT"""
    with gzip.open(path, 'rt') as f:
        for r in csv.DictReader(f):
            h = int(r['height'])
            if h > LAST_HEIGHT: break
            if h >= 1: yield int(r['time']), int(r['ntx']) - 1


def daily(rows, days):
    idx = {d: i for i, d in enumerate(days)}
    blocks, pay, hours = [0] * len(days), [0] * len(days), [[0] * 24 for _ in days]
    for t, p in rows:
        x = dt.datetime.fromtimestamp(min(t, END_TS - 1), dt.timezone.utc)
        i = idx[x.date()]
        blocks[i] += 1; pay[i] += p; hours[i][x.hour] += p
    return blocks, pay, hours


def trailing(pay):
    """median of the 28 calendar days before each day (all of them when fewer; 0 for the first day)"""
    out, win = [], []
    for i, p in enumerate(pay):
        n = len(win)
        out.append(0 if not n else win[n // 2] if n % 2 else (win[n // 2 - 1] + win[n // 2]) / 2)
        bisect.insort(win, p)
        if len(win) > BACK: win.pop(bisect.bisect_left(win, pay[i - BACK]))
    return out


def flag(pay, med, k):
    return [m is not None and p >= k * m and p >= FLOOR for p, m in zip(pay, med)]


def clean_flags(pay, k=3):
    flags, med = [], []
    for i, p in enumerate(pay):
        w = [pay[j] for j in range(max(0, i - BACK), i) if not flags[j]]
        m = statistics.median(w) if w else (0 if i == 0 else None)
        med.append(m); flags.append(m is not None and p >= k * m and p >= FLOOR)
    return flags, med


def two_sided(pay):
    return [statistics.median(pay[max(0, i - BACK):i] + pay[i + 1:i + 1 + BACK]) for i in range(len(pay))]


def primary(days, pay, flags, w2=W2_START):
    s = {'w2': [0, 0, 0], 'w3': [0, 0, 0]}                 # transactions on burst days, on other days, number of other days
    burst_days = 0
    for d, p, f in zip(days, pay, flags):
        if d < w2: continue
        a = s['w2' if d < W3_START else 'w3']
        if f:
            a[0] += p; burst_days += d >= W3_START
        else:
            a[1] += p; a[2] += 1
    out = {'burst_days_w3': burst_days}
    t2, t3 = sum(s['w2'][:2]), sum(s['w3'][:2])
    if min(t2, t3) < MIN_WINDOW:
        return out | {'outcome': 'O5', 'error': 'W2 or W3 has fewer than 100 transactions'}
    try:
        c = ratio(s['w3'][0], t3, 'C')
        out['C'] = c
        r = ratio(ratio(s['w3'][1], s['w3'][2], 'R, W3 other days'), ratio(s['w2'][1], s['w2'][2], 'R, W2 other days'), 'R')
    except Undefined as e:
        return out | {'outcome': 'O5', 'error': str(e)}
    out['R'] = r
    out['counts'] = {k: {'transactions_burst_days': blank(v[0]), 'transactions_other_days': blank(v[1]), 'other_days': v[2]} for k, v in s.items()}
    out['outcome'] = {(1, 1): 'O1', (1, 0): 'O2', (0, 1): 'O3', (0, 0): 'O4'}[(c > BAR_C, r >= BAR_R)]
    return out


def no_rule(days, pay):
    w2 = [p for d, p in zip(days, pay) if W2_START <= d < W3_START]
    w3 = sorted((p for d, p in zip(days, pay) if d >= W3_START), reverse=True)
    if not w2 or not w3: raise Undefined('S6: a window has no days')
    m2, m3 = statistics.median(w2), statistics.median(w3)
    out = {'median_day_w2': m2, 'median_day_w3': m3}
    try: out['median_ratio'] = ratio(m3, m2, 'S6 median ratio')
    except Undefined as e: out['median_ratio_error'] = str(e)
    if not sum(w3): raise Undefined('S6: W3 has no transactions')
    got = n = 0
    while 2 * got < sum(w3): got += w3[n]; n += 1
    return out | {'days_holding_half_of_w3': n, 'days_w3': len(w3)}


def episodes(days, pay, flags):
    out = []
    for i, f in enumerate(flags):
        if not f: continue
        if i and flags[i - 1]: out[-1][1] = days[i]; out[-1][2] += 1; out[-1][3] += pay[i]
        else: out.append([days[i], days[i], 1, pay[i]])
    return out


def blank(x):
    return '' if 1 <= x < 10 else x


def table(units, blocks, pay, flags):
    """units: (name, day indexes)"""
    rows = []
    for name, ix in units:
        on = sum(pay[i] for i in ix if flags[i])
        tot = sum(pay[i] for i in ix)
        rows.append([name, len(ix), sum(blocks[i] for i in ix), blank(tot), sum(flags[i] for i in ix), blank(on), blank(tot - on)])
    return rows


def cell(x):
    return None if x == '' else int(x)


def share(a, b):
    return '' if a is None or not b or 1 <= a < 10 or b < 10 else round(100 * a / b, 1)


def shape(node, days, pay, flags):
    """Table 4. Three denominators, each written in its own column: the month's transactions, their outputs, and the outputs that
    could be watched for a full day. The last column says whether the month's figures exist without its burst days."""
    with open(os.path.join(node, 'counts.csv')) as f: cnt = {(r['scope'], r['unit']): r for r in csv.DictReader(f) if r['unit_type'] == 'month'}
    with open(os.path.join(node, 'moved_on.csv')) as f:
        mov = {(r['scope'], r['unit']): r for r in csv.DictReader(f) if r['unit_type'] == 'month' and r['output_kind'] == 'noncoinbase_all'}
    out = []
    for m in range(1, 13):
        u = f'2010-{m:02d}'
        ix = [i for i, d in enumerate(days) if (d.year, d.month) == (2010, m)]
        for scope in ('all', 'excl_burst_2010-04-18') if m == 4 else ('all',):
            use = [i for i in ix if scope == 'all' or days[i] != APR18]
            c, v = cnt[(scope, u)], mov[(scope, u)]
            g = lambda k: cell(c[k])
            burst = any(flags[i] for i in ix)
            without = 'no burst day in the month' if not burst else 'this row' if scope != 'all' else 'next row' if m == 4 else 'not available'
            out.append([u, scope, c['noncoinbase_tx'], share(sum(pay[i] for i in use if flags[i]), sum(pay[i] for i in use)), c['noncoinbase_outputs'],
                        share(g('out_0.01_to_lt_0.1'), g('noncoinbase_outputs')), share(g('out_ge_50'), g('noncoinbase_outputs')),
                        share(g('noncoinbase_tx_with_new_script_output'), g('noncoinbase_tx')), v['observable_1d'], share(cell(v['moved_on_1d']), cell(v['observable_1d'])), without])
    return out


def late(rows):
    """blocks (and their transactions) whose clock lies after 2010"""
    x = [p for t, p in rows if t >= END_TS]
    return {'late_blocks': len(x), 'late_transactions': blank(sum(x))}


def analyse(days, blocks, pay, hours, node=None, order=None):
    """order: names of the sensitivity rows to run (tests pass a broken one)"""
    med = trailing(pay)
    head = flag(pay, med, 3)
    res = {'primary': primary(days, pay, head), 'sensitivity': {}, 'tables': {}, 'errors': {}}

    def s3():
        fl, m = clean_flags(pay)
        return primary(days, pay, fl) | {'undefined_days': sum(x is None for x in m)}
    sens = {'S1_2x': lambda: primary(days, pay, flag(pay, med, 2)), 'S2_5x': lambda: primary(days, pay, flag(pay, med, 5)),
            'S3_clean_median': s3, 'S4_two_sided': lambda: primary(days, pay, flag(pay, two_sided(pay), 3)),
            'S5_from_12_oct': lambda: primary(days, pay, head, W2_ALT), 'S6_no_rule': lambda: no_rule(days, pay)}
    sens.update(order or {})
    ix = range(len(days))
    wins = [('W1', [i for i in ix if days[i] < W2_START]), ('W2', [i for i in ix if W2_START <= days[i] < W3_START]), ('W3', [i for i in ix if days[i] >= W3_START])]
    months = [(m, [i for i in ix if f'{days[i]:%Y-%m}' == m]) for m in sorted({f'{d:%Y-%m}' for d in days})]
    top3 = lambda i: sum(sorted(hours[i], reverse=True)[:3]) / pay[i]
    tabs = {'windows': lambda: table(wins, blocks, pay, head), 'months': lambda: table(months, blocks, pay, head),
            'burst_days': lambda: [[str(days[i]), pay[i], med[i], round(100 * top3(i), 1), 'yes' if top3(i) >= .5 else 'no'] for i in ix if head[i]],
            'episodes': lambda: [[str(a), str(b), n, p] for a, b, n, p in episodes(days, pay, head)]}
    if node: tabs['shape'] = lambda: shape(node, days, pay, head)
    for part, jobs in (('sensitivity', sens), ('tables', tabs)):
        for k, fn in jobs.items():
            try: res[part][k] = fn()
            except Exception as e: res['errors'][k] = f'{type(e).__name__}: {e}'
    return res


HEAD = {'windows': 'window,days,blocks,transactions,burst_days,transactions_burst_days,transactions_other_days',
        'burst_days': 'date,transactions,median_before,top3_hour_share_pct,narrow', 'episodes': 'first_day,last_day,days,transactions',
        'shape': 'month,scope,transactions,pct_of_transactions_on_burst_days,outputs,pct_of_outputs_0.01_to_0.1_btc,pct_of_outputs_50_btc_or_more,'
                 'pct_of_transactions_with_new_script,outputs_watched_1_day,pct_of_watched_outputs_spent_within_1_day,figures_without_burst_days'}
HEAD['months'] = HEAD['windows'].replace('window', 'month', 1)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--blocks', required=True); a.add_argument('--node', required=True); a.add_argument('--out', required=True)
    a = a.parse_args()
    days = calendar()
    rows = list(load_blocks(a.blocks))
    res = analyse(days, *daily(rows, days), node=a.node) | late(rows)
    os.makedirs(a.out, exist_ok=True)
    tabs = res.pop('tables')
    with open(os.path.join(a.out, 'results.json'), 'w') as f: json.dump(res, f, indent=1); f.write('\n')
    for k, rows in tabs.items():
        with open(os.path.join(a.out, k + '.csv'), 'w', newline='') as f:
            f.write(HEAD[k] + '\n'); csv.writer(f, lineterminator='\n').writerows(rows)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
