#!/usr/bin/env python3
"""validate_dec14.py: mechanical validation of the shared confirmation scan (scan_dec14.py) BEFORE any analysis runs,
separately for each study (founder review Dec 14 14:39Z). It opens no outcome measure: every check is a count identity,
a coverage check, a label check or a reconciliation against the node's own getblockstats (an independent code path in
Bitcoin Core, computed from undo data rather than from our parser). A study whose checks fail is NOT analysed.

Checks
  common   parts: every 2,000-block part present, contiguous, START..END covered exactly once
           sample exclusion: excluded share of transactions 0.90-1.10% overall and 0.80-1.20% in every year
           reconciliation (node RPC, parts chosen before the scan by a fixed seed = END): for the first part, the last
           part and 3 random parts, per part: blocks counted = heights in the part; our tx + sample_tx = sum(txs - 1);
           our block weight = sum of getblock weight; our fees <= sum(totalfee) and >= 95% of it (the excluded
           ~1% sample pays the rest)
  p154     every day 2015-01-01..end has >= 1 block; classes, input bins, value bands, R bands, input types are known
           labels; per day: merges <= non-inscription transactions; strict-merge count in input bins = strict count in
           classes; value-band input count = strict inputs; fee-histogram total <= non-inscription transactions
  p022     every day 2015-01-01..end present; output-type table equals the OP_RETURN-excluded shapes per day and bin; shape keys well formed (1-2 inputs, 1-2 outputs, flags in {0,1}); bins
           'z' or an integer 0-1600; per day: payment-shape total <= non-inscription transactions; Kraken file covers
           every day 2015-01-01..end; CPI file covers every month 2015-01 to the end month minus 2 (carry-forward of
           at most 2 months, as study022.cpi_at allows)
  pf17     every month 2015-01..end month present; ages 0-24 only; value bands known; per month: spends counted
           at ages 0-24 > 0
Output: <out> JSON {common: {...}, p154: {pass, checks}, p022: {...}, pf17: {...}}. Exit 0 always; the run script reads
the pass flags. Run: python3 -I validate_dec14.py --parts DIR --start H --end H --end-day D --end-month M
                     --kraken F --cpi F --cookie F --out F   (--no-rpc only for the synthetic test)"""
import argparse, base64, collections, csv, datetime as dt, glob, gzip, json, os, random, re, urllib.request

CLASSES = {'strict', 'probable', 'ambiguous'}
IBINS = {'3_9', '10_49', '50_99', '100_499', '500p'}
VBANDS = {'lt1k', '1k_10k', '10k_100k', '100k_1m', '1m_10m', '10m_plus'}
RBANDS = {'lt0.5', '0.5_1', '1_5', '5_20', '20_50', '50p'}
F17BANDS = {'lt100k', '100k_1m', '1m_10m', '10m_100m', '100m_plus'}
P022KEY = re.compile(r'^\d{4}-\d{2}-\d{2}\|[12]x[12]\|[01]{3}$')


def days(a, b):
    d, e = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    while d <= e: yield d.isoformat(); d += dt.timedelta(days=1)


def months(a, b):
    y, m = map(int, a.split('-')); Y, M = map(int, b.split('-'))
    while (y, m) <= (Y, M): yield f'{y:04d}-{m:02d}'; y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def chk(lst, name, ok, detail=''):
    lst.append({'check': name, 'pass': bool(ok), 'detail': detail}); return ok


def load(parts_dir):
    P = []
    for f in sorted(glob.glob(os.path.join(parts_dir, 'part_*.json.gz'))):
        with gzip.open(f, 'rt') as g: P.append(json.load(g))
    return P


def merge(P):
    tot = collections.defaultdict(collections.Counter); fee = collections.defaultdict(collections.Counter)
    cls = collections.defaultdict(collections.Counter); sbin = collections.defaultdict(collections.Counter)
    sval = collections.defaultdict(collections.Counter); srb = collections.defaultdict(collections.Counter)
    p022 = collections.defaultdict(collections.Counter); p022t = collections.defaultdict(collections.Counter); f17 = collections.Counter()
    seen_year = collections.defaultdict(collections.Counter)
    for p in P:
        for D, k in ((tot, 'tot'), (fee, 'fee'), (cls, 'cls'), (sbin, 'sbin'), (sval, 'sval'), (srb, 'srb')):
            for key, c in p['p154'][k].items(): D[key].update(c)
        for key, c in p['p022'].items(): p022[key].update(c)
        for key, c in p['p022t'].items(): p022t[key].update(c)
        f17.update(p['pf17'])
        yr = min(p['p154']['tot'])[:4] if p['p154']['tot'] else '?'
        seen_year[yr].update(p['seen'])   # a part is filed under its first day's year (parts are ~2 weeks long)
    return tot, fee, cls, sbin, sval, srb, p022, p022t, f17, seen_year


class RPC:
    def __init__(self, cookie):
        u, p = open(cookie).read().strip().split(':', 1)
        self.auth = 'Basic ' + base64.b64encode(f'{u}:{p}'.encode()).decode()
    def call(self, method, *params):
        req = urllib.request.Request('http://localhost:8332', data=json.dumps({'jsonrpc': '1.0', 'id': 'val', 'method': method, 'params': list(params)}).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': self.auth})
        j = json.loads(urllib.request.urlopen(req, timeout=600).read())
        if j.get('error'): raise RuntimeError(j['error'])
        return j['result']


def reconcile(part, rpc):
    txs = fees = w = 0; n = 0
    for h in range(part['b0'], part['h1'] + 1):
        bh = rpc.call('getblockhash', h)
        s = rpc.call('getblockstats', bh, ['txs', 'totalfee'])
        txs += s['txs'] - 1; fees += s['totalfee']; w += rpc.call('getblock', bh, 1)['weight']; n += 1
    our = collections.Counter()
    for c in part['p154']['tot'].values(): our.update(c)
    seen = part['seen']
    return {'b0': part['b0'], 'h1': part['h1'], 'heights': n, 'node_txs': txs, 'node_fees': fees, 'node_weight': w,
            'our_blocks': our['n_blk'], 'our_txs': seen.get('tx', 0) + seen.get('sample_tx', 0), 'our_n_tx': our['n_tx'],
            'our_fees': our['sat'], 'our_weight': our['blk_w']}


def main():
    a = argparse.ArgumentParser()
    for k in ('parts', 'end-day', 'end-month', 'kraken', 'cpi', 'out'): a.add_argument('--' + k, required=True)
    a.add_argument('--start', type=int, required=True); a.add_argument('--end', type=int, required=True)
    a.add_argument('--cookie', dest='login'); a.add_argument('--no-rpc', action='store_true')
    o = a.parse_args()
    P = sorted(load(o.parts), key=lambda p: p['b0'])
    tot, fee, cls, sbin, sval, srb, p022, p022t, f17, seen_year = merge(P)
    R = {'common': {'checks': []}, 'p154': {'checks': []}, 'p022': {'checks': []}, 'pf17': {'checks': []}}

    # common: parts
    C = R['common']['checks']
    want = list(range(o.start, o.end + 1, 2000))
    chk(C, 'all parts present', [p['b0'] for p in P] == want, f'{len(P)} of {len(want)}')
    contig = all(P[i]['h1'] + 1 == P[i + 1]['b0'] for i in range(len(P) - 1)) and P and P[-1]['h1'] == o.end
    chk(C, 'parts contiguous, START..END exactly once', contig)
    # common: sample exclusion
    allseen = collections.Counter()
    for c in seen_year.values(): allseen.update(c)
    share = allseen['sample_tx'] / max(1, allseen['sample_tx'] + allseen['tx'])
    chk(C, 'excluded discovery-sample share 0.90-1.10%', 0.009 <= share <= 0.011, f'{100 * share:.3f}%')
    bad = {y: round(100 * c['sample_tx'] / max(1, c['sample_tx'] + c['tx']), 3) for y, c in seen_year.items()
           if not 0.008 <= c['sample_tx'] / max(1, c['sample_tx'] + c['tx']) <= 0.012}
    chk(C, 'excluded share 0.80-1.20% in every year', not bad, json.dumps(bad))
    # common: node reconciliation
    if o.no_rpc:
        chk(C, 'node reconciliation', True, 'skipped (--no-rpc, synthetic test only)')
    else:
        rng = random.Random(o.end); idx = sorted({0, len(P) - 1, *rng.sample(range(1, max(2, len(P) - 1)), min(3, max(0, len(P) - 2)))})
        rpc = RPC(o.login); rec = [reconcile(P[i], rpc) for i in idx]; R['common']['reconciliation'] = rec
        chk(C, 'blocks counted = heights', all(r['our_blocks'] == r['heights'] for r in rec))
        chk(C, 'transactions: ours + sample = node (getblockstats txs - coinbase)', all(r['our_txs'] == r['node_txs'] and r['our_n_tx'] == r['our_txs'] - (P[i]['seen'].get('sample_tx', 0)) for r, i in zip(rec, idx)))
        chk(C, 'block weight = node (getblock weight)', all(r['our_weight'] == r['node_weight'] for r in rec))
        chk(C, 'fees: 95-100% of node totalfee (sample pays the rest)', all(0.95 * r['node_fees'] <= r['our_fees'] <= r['node_fees'] for r in rec),
            json.dumps([round(r['our_fees'] / max(1, r['node_fees']), 4) for r in rec]))
    common_ok = all(c['pass'] for c in C)

    # p154
    S = R['p154']['checks']
    span = list(days('2015-01-01', o.end_day))
    miss = [d for d in span if tot.get(d, {}).get('n_blk', 0) < 1]
    chk(S, 'every day has >= 1 block', not miss, f'{len(miss)} missing' + (f', first {miss[:3]}' if miss else ''))
    labels = (all(k.split('|')[1] in CLASSES for k in cls) and all(k.split('|')[1] in IBINS for k in sbin)
              and all(set(c) <= VBANDS and k.split('|')[1] in IBINS for k, c in sval.items()) and all(set(c) <= RBANDS for c in srb.values()))
    chk(S, 'known labels (classes, input bins, value bands, R bands)', labels)
    per = collections.defaultdict(collections.Counter)
    for k, c in cls.items():
        d, kl = k.split('|'); per[d]['merges'] += c['n']
        if kl == 'strict': per[d]['strict_n'] += c['n']; per[d]['strict_in'] += c['inputs']
    for k, c in sbin.items(): per[k.split('|')[0]]['sbin_n'] += c['n']
    for k, c in sval.items(): per[k.split('|')[0]]['sval_in'] += sum(c.values())
    for d, c in fee.items(): per[d]['fee_n'] += sum(c.values())
    nonins = {d: c['n_tx'] - c['n_insc'] for d, c in tot.items()}
    v1 = [d for d, c in per.items() if c['merges'] > nonins.get(d, 0)]
    v2 = [d for d, c in per.items() if c['sbin_n'] != c['strict_n']]
    v3 = [d for d, c in per.items() if c['sval_in'] != c['strict_in']]
    v4 = [d for d, c in per.items() if c['fee_n'] > nonins.get(d, 0)]
    chk(S, 'merges <= non-inscription transactions (every day)', not v1, f'{len(v1)} days')
    chk(S, 'strict merges in input bins = strict merges in classes', not v2, f'{len(v2)} days')
    chk(S, 'value-band inputs = strict-merge inputs', not v3, f'{len(v3)} days')
    chk(S, 'fee histogram <= non-inscription transactions', not v4, f'{len(v4)} days')

    # p022
    Q = R['p022']['checks']
    keys_ok = all(P022KEY.match(k) for k in p022)
    bins_ok = all(b == 'z' or (b.isdigit() and 0 <= int(b) <= 1600) for c in p022.values() for b in c)
    chk(Q, 'shape keys well formed', keys_ok); chk(Q, 'bins z or 0-1600', bins_ok)
    pday = collections.Counter()
    for k, c in p022.items(): pday[k[:10]] += sum(c.values())
    miss = [d for d in span if pday.get(d, 0) < 1]
    chk(Q, 'every day has payment-shape counts', not miss, f'{len(miss)} missing')
    over = [d for d, n in pday.items() if n > nonins.get(d, 0)]
    chk(Q, 'payment shapes <= non-inscription transactions', not over, f'{len(over)} days')
    # descriptive output-type table (smallest output's script type, OP_RETURN-excluded) must equal the OP_RETURN-excluded
    # shapes bin by bin, per day
    opx = collections.defaultdict(collections.Counter); typ = collections.defaultdict(collections.Counter)
    for k, c in p022.items():
        if k.split('|')[2][0] == '0': opx[k[:10]].update(c)
    for k, c in p022t.items(): typ[k[:10]].update(c)
    bad = [d for d in set(opx) | set(typ) if opx[d] != typ[d]]
    chk(Q, 'output-type table equals OP_RETURN-excluded shapes per day and bin', not bad, f'{len(bad)} days')
    kd = set()
    try:
        with open(o.kraken) as f:
            for row in csv.DictReader(r for r in f if not r.startswith('#')): kd.add((row.get('date') or row.get('day') or '')[:10])
    except OSError as e: kd = set(); Q.append({'check': 'kraken readable', 'pass': False, 'detail': str(e)})
    km = [d for d in span if d not in kd]
    chk(Q, 'Kraken price covers every day', not km, f'{len(km)} missing' + (f', first {km[:3]}' if km else ''))
    cm = set()
    try:
        with open(o.cpi) as f:
            for row in csv.DictReader(r for r in f if not r.startswith('#')): cm.add((row.get('month') or row.get('date') or '')[:7])
    except OSError as e: Q.append({'check': 'CPI readable', 'pass': False, 'detail': str(e)})
    y, m = map(int, o.end_day[:7].split('-')); m -= 2
    while m < 1: y, m = y - 1, m + 12
    cmiss = [x for x in months('2015-01', f'{y:04d}-{m:02d}') if x not in cm]
    chk(Q, 'CPI covers 2015-01 to end month minus 2', not cmiss, f'{len(cmiss)} missing')

    # pf17
    F = R['pf17']['checks']
    ages_ok = all(0 <= int(k.split('|')[2]) <= 24 for k in f17)
    band_ok = all(k.split('|')[1] in F17BANDS for k in f17)
    chk(F, 'ages 0-24 only', ages_ok); chk(F, 'known value bands', band_ok)
    mon = collections.Counter()
    for k, n in f17.items(): mon[k[:7]] += n
    mm = [x for x in months('2015-01', o.end_month) if mon.get(x, 0) < 1]
    chk(F, 'every month 2015-01..end month has spends at ages 0-24', not mm, f'{len(mm)} missing')

    for s in ('p154', 'p022', 'pf17'):
        R[s]['pass'] = common_ok and all(c['pass'] for c in R[s]['checks'])
    R['common']['pass'] = common_ok
    json.dump(R, open(o.out, 'w'), indent=1)
    print('validation:', ', '.join(f"{s} {'PASS' if R[s]['pass'] else 'FAIL'}" for s in ('p154', 'p022', 'pf17')))


if __name__ == '__main__':
    main()
