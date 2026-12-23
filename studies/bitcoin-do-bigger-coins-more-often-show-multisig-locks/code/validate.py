#!/usr/bin/env python3
"""validate.py: mandatory checks on the F95 / F96 day parts BEFORE any hypothesis is computed (PF95 section 8, PF96
section 1). Computes no hypothesis statistic. Writes validation.json with 'pass'; a failure stops the run. Mismatch
reports hold counts only (never heights, amounts or records).
  1  every day in range has a part; blocks read = heights the header map puts on that day; each block's transaction
     count matches nTx; tx_disc + tx_held + blocks = transactions read
  2  record reproduction: the discovery records this code rebuilt equal, record for record, the scan-2 discovery
     sample's records for the same heights
  3  discovery share of non-coinbase transactions in [0.95%, 1.05%] in each year 2012-2025 read by the studies (full
     run; 2025 to Dec 17); short run: pooled over the range
  4  internal totals: F96 BTC-band inputs = inputs read, per set; F95 eligible + coinbase-only = transactions; placed
     transactions <= eligible
  5  (full) F96 sampling frame: discovery share of single-input spends per BTC band in each era in [0.95%, 1.05%]
     (binomial z reported beside it)
  6  (full) the four exploration queries (qf95_02, qf95_03, qf96_02, qf96_03), frozen copies, rerun on the rebuilt
     discovery records reproduce their published outputs byte for byte (SHA-256 of each output equals its RUN.json)
  7  (full) PF95 checksum record: SHA-256 over the sampling-rule version, the boundaries, the frozen code hashes and
     the sorted per-year (held-out count, discovery count)
Usage: python3 -I validate.py --parts DIR --disc DIR --sample SCAN2_SAMPLE_DIR --headers H.json.gz --from D0 --to D1
       --out validation.json [--full --lib LIB --queries QDIR --repo REPO --price PRICE]
"""
import argparse, collections, glob, gzip, hashlib, json, math, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import day_range
from scan_f95_f96 import day_of

QUERIES = {'qf95_02_calendar_age_and_anniversary': ('age.csv', False), 'qf95_03_anniversary_large_lots_pooled': ('anniv.csv', False),
           'qf96_02_revealed_scripts_by_stake': ('arrangements.csv', False), 'qf96_03_arrangements_by_dollar_stake': ('arrangements_usd.csv', True)}
F96_ERAS = {'2013-16': ('2013-01-01', '2016-12-31'), '2017-19': ('2017-01-01', '2019-12-31'),
            '2020-22': ('2020-01-01', '2022-12-31'), '2023-25': ('2023-01-01', '2025-12-17')}
BANDS = ['<0.01', '0.01-0.1', '0.1-1', '1-10', '10-100', '100+']

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def canon(r): return json.dumps(r, sort_keys=True, separators=(',', ':'))
def dig(r): return hashlib.blake2b(canon(r).encode(), digest_size=16).digest()

def main():
    ap = argparse.ArgumentParser()
    for a in ('--parts', '--disc', '--sample', '--headers', '--from', '--to', '--out'): ap.add_argument(a, required=True)
    ap.add_argument('--full', action='store_true'); ap.add_argument('--lib'); ap.add_argument('--queries'); ap.add_argument('--repo'); ap.add_argument('--price')
    o = ap.parse_args(); d0, d1 = getattr(o, 'from'), o.to
    res = {'range': [d0, d1], 'checks': {}}
    D = {}                                  # day -> small summary (parts are read one at a time to keep memory low)
    for f in sorted(glob.glob(os.path.join(o.parts, 'day_*.json.gz'))):
        with gzip.open(f, 'rt') as fh: r = json.load(fh)
        sm = {k: r[k] for k in ('blocks', 'block_tx', 'nTx_mismatch', 'tx_disc', 'tx_held')}
        ok = True
        for s in ('disc', 'held'):
            nb = sum(v[0] for k, v in r['F96'].items() if k.startswith(s + '|') and k.split('|')[2] == 'btc')
            nu = sum(v[0] for k, v in r['F96'].items() if k.startswith(s + '|') and k.split('|')[2] == 'usd')
            el, cbonly = r['F95x'][s]
            placed = sum(v[0] for k, v in r['F95'].items() if k.startswith(s + '|'))
            if nb != r['in_' + s] or nu not in (0, nb) or el + cbonly != r['tx_' + s] or placed > el: ok = False
        sm['totals_ok'] = ok
        b1 = collections.Counter()
        for k, v in r['F96'].items():
            s, nic, basis, band, _, _ = k.split('|')
            if nic == '1' and basis == 'btc': b1[(s, band)] += v[0]
        sm['single_by_band'] = b1
        D[r['day']] = sm
    with gzip.open(o.headers, 'rt') as f: H = json.load(f)
    per_day = collections.Counter(day_of(t) for t, _ in H)
    heights = {h for h, (t, _) in enumerate(H) if d0 <= day_of(t) <= d1}
    days = [x for x in day_range(d0, d1) if per_day[x]]
    # 1
    c1 = {'missing_days': [x for x in days if x not in D], 'block_count_mismatch': [], 'nTx_mismatch_days': [], 'tx_sum_mismatch': []}
    for x in days:
        r = D.get(x)
        if not r: continue
        if r['blocks'] != per_day[x]: c1['block_count_mismatch'].append(x)
        if r['nTx_mismatch']: c1['nTx_mismatch_days'].append(x)
        if r['tx_disc'] + r['tx_held'] + r['blocks'] != r['block_tx']: c1['tx_sum_mismatch'].append(x)
    c1['days'] = len(days); c1['pass'] = len(days) > 0 and not any(c1[k] for k in ('missing_days', 'block_count_mismatch', 'nTx_mismatch_days', 'tx_sum_mismatch'))
    # 2
    mine = collections.Counter()
    for f in glob.glob(os.path.join(o.disc, 'sample_*.jsonl.gz')):
        if not d0 <= os.path.basename(f)[7:17] <= d1: continue
        with gzip.open(f, 'rt') as fh:
            for line in fh: mine[dig(json.loads(line))] += 1
    theirs = collections.Counter(); lo, hi = (min(heights), max(heights)) if heights else (0, -1)
    for f in sorted(glob.glob(os.path.join(o.sample, 'sample_*.jsonl.gz'))):
        b0 = int(os.path.basename(f)[7:14])
        if b0 + 2000 <= lo or b0 > hi: continue
        with gzip.open(f, 'rt') as fh:
            for line in fh:
                r = json.loads(line)
                if r['h'] in heights: theirs[dig(r)] += 1
    only_mine = sum((mine - theirs).values()); only_theirs = sum((theirs - mine).values())
    c2 = {'records_rebuilt': sum(mine.values()), 'records_scan2': sum(theirs.values()), 'only_rebuilt': only_mine,
          'only_scan2': only_theirs, 'pass': only_mine == 0 and only_theirs == 0 and sum(mine.values()) > 0}
    # 3
    Y = collections.defaultdict(lambda: [0, 0, 0])
    for x in days:
        r = D.get(x)
        if r: Y[x[:4]][0] += r['tx_disc']; Y[x[:4]][1] += r['tx_held']; Y[x[:4]][2] += 1
    share = {y: v[0] / (v[0] + v[1]) for y, v in sorted(Y.items()) if v[0] + v[1]}
    # full run: every year either study reads (2012-2025; 2025 to Dec 17), partial years included; short run: pooled
    full_years = sorted(y for y in Y if o.full and '2012' <= y <= '2025')
    pooled = sum(v[0] for v in Y.values()) / max(1, sum(v[0] + v[1] for v in Y.values()))
    c3 = {'share_by_year': share, 'checked_years': full_years, 'pooled_share': pooled,
          'pass': all(0.0095 <= share[y] <= 0.0105 for y in full_years) if full_years else 0.0095 <= pooled <= 0.0105}
    # 4
    bad4 = [x for x in days if x in D and not D[x]['totals_ok']]
    c4 = {'days_failing': len(bad4), 'pass': not bad4}
    res['checks'] = {'1_counts': c1, '2_record_reproduction': c2, '3_split': c3, '4_internal_totals': c4}
    if o.full:
        # 5
        E = {}
        for e, (a, b) in F96_ERAS.items():
            n = collections.Counter()
            for x in day_range(a, b):
                if x in D: n.update(D[x]['single_by_band'])
            E[e] = {}
            for band in BANDS:
                dsc, tot = n[('disc', band)], n[('disc', band)] + n[('held', band)]
                sh = dsc / tot if tot else None
                z = (sh - 0.01) / math.sqrt(0.01 * 0.99 / tot) if tot else None
                E[e][band] = {'n': tot, 'share': sh, 'binomial_z': z, 'in_band': sh is not None and 0.0095 <= sh <= 0.0105}
        res['checks']['5_f96_frame_by_band_and_era'] = {'by_era': E, 'pass': all(v['in_band'] for e in E.values() for v in e.values())}
        # 6
        rep = {}
        for q, (fn, needs_price) in QUERIES.items():
            with tempfile.TemporaryDirectory() as tmp:
                cmd = [sys.executable, '-I', os.path.join(o.queries, q + '.py'), '--sample', o.disc]
                if needs_price: cmd += ['--price', o.price]
                subprocess.run(cmd + ['--out', tmp], check=True, stdout=subprocess.DEVNULL)
                got = sha(os.path.join(tmp, fn))
            want = json.load(open(os.path.join(o.repo, 'explore', 'results', q, 'RUN.json')))['outputs_sha256'][fn]
            rep[q] = {'output': fn, 'sha256_rebuilt': got, 'sha256_published': want, 'match': got == want}
        res['checks']['6_query_reproduction'] = {'queries': rep, 'pass': all(v['match'] for v in rep.values())}
        # 7
        code = {os.path.basename(p): sha(p) for p in sorted(glob.glob(os.path.join(o.lib, '*.py')))}
        record = {'sampling_rule': 'txid[-8:] read as a number % 100 == 0 -> discovery sample (scan 2, Dec 10, 2026)',
                  'boundaries': {'F95': ['2012-01-01', '2025-12-17', 'non-coinbase transactions; eligible inputs not coinbase-origin'],
                                 'F96': ['2013-01-01', '2025-12-17', 'every input of every non-coinbase transaction']},
                  'code_sha256': code,
                  'per_year_held_disc': [[y, Y[y][1], Y[y][0]] for y in sorted(Y)]}
        res['checks']['7_checksum_record'] = {'record': record, 'sha256': hashlib.sha256(canon(record).encode()).hexdigest(), 'pass': True}
    res['pass'] = all(c['pass'] for c in res['checks'].values())
    json.dump(res, open(o.out, 'w'), indent=1)
    print('validation', 'PASS' if res['pass'] else 'FAIL', {k: v['pass'] for k, v in res['checks'].items()})

if __name__ == '__main__':
    main()
