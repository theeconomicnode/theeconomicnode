#!/usr/bin/env python3
"""Synthetic tests for the #13 confirmation code (protocol P013-protocol.md). No chain data. Must pass before the
collection starts. Checks: collect013_odd keeps exactly the odd half; the validation gate stops before any outcome;
decision rules and success classes at their edges; a population that switches from sats-fixed (early) to
dollar-fixed (late) gives H1, H2 and H3 supported and 'confirmed'; a population with no denomination gives no
supported hypothesis. Usage: python3 -I test_p013.py"""
import datetime as dt, hashlib, importlib.util, json, math, os, shutil, struct, sys, tempfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import studyp013 as T
_spec = importlib.util.spec_from_file_location('collect013_odd', os.path.join(HERE, 'collect013_odd.py'))
CO = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(CO)
C = T.C; MD = T.MD
REC = struct.Struct('<8sIQB')
TMP = tempfile.mkdtemp()
FAILS = []
def check(cond, msg):
    print(('  PASS ' if cond else '  FAIL ') + msg)
    if not cond: FAILS.append(msg)

# ---- collector half rule ----
scripts = [bytes([i, j]) for i in range(64) for j in range(4)]
check(all(CO.confirmation_half(s) == (hashlib.sha256(s).digest()[0] % 2 == 1) for s in scripts), 'collector keeps exactly the odd first-byte half')
check(0.4 < np.mean([CO.confirmation_half(s) for s in scripts]) < 0.6, 'odd half is about half of scripts')

# ---- decision rules ----
check(T.decide(1.0, 3.0, 1.0) == 'supported', 'lower bound 1.0 -> supported')
check(T.decide(0.99, 3.0, 1.0) == 'inconclusive', 'lower bound 0.99 -> inconclusive')
check(T.decide(-0.2, 0.49, 1.0) == 'contradicted', 'upper bound 0.49 -> contradicted')
check(T.decide(0.1, 0.5, 1.0) == 'inconclusive', 'upper bound 0.5 -> inconclusive (detectable is not meaningful)')
check(T.decide(5.0, 9.0, 5.0) == 'supported' and T.decide(0, 2.49, 5.0) == 'contradicted', 'H3 thresholds 5 / 2.5')
mk = lambda o1, p1, o2: {'H1': {'outcome': o1, 'point': p1}, 'H2': {'outcome': o2}}
check(T.success_class(mk('supported', 2.9, 'supported')) == 'confirmed', 'point 2.9 (>= half of 5.77) -> confirmed')
check(T.success_class(mk('supported', 2.8, 'supported')) == 'confirmed but materially smaller than the exploration', 'point 2.8 -> materially smaller')
check(T.success_class(mk('supported', 3.0, 'inconclusive')) == 'partly confirmed', 'one of H1/H2 -> partly confirmed')
check(T.success_class(mk('inconclusive', 0.8, 'supported')) == 'partly confirmed', 'H2 only -> partly confirmed')
check(T.success_class(mk('inconclusive', 0.8, 'inconclusive')) == 'not confirmed at a meaningful size', 'neither -> not confirmed')
check(T.success_class(mk('contradicted', 0.1, 'contradicted')) == 'contradicted', 'H1 contradicted -> contradicted')

# ---- synthetic chain 2011-2026 ----
D0 = dt.date(2009, 1, 1); PSTART = dt.date(2011, 1, 1); NDAYS = (dt.date(2026, 12, 1) - PSTART).days
r = np.random.default_rng(7); lp = [math.log(5.0)]
for i in range(1, NDAYS): lp.append(lp[-1] + r.normal(0.001, 0.04))
PRICE = [round(math.exp(x), 4) for x in lp]
PRICE_PATH = os.path.join(TMP, 'price.json'); json.dump({'start': (PSTART - D0).days, 'data': PRICE}, open(PRICE_PATH, 'w'))
T0 = int(dt.datetime(2011, 1, 1, 12, tzinfo=dt.timezone.utc).timestamp())
DAY = lambda y: (dt.date(y, 1, 1) - PSTART).days

def gen(kind, n, seed, lo, hi):
    rg = np.random.default_rng(seed); out = []
    for _ in range(n):
        start = int(rg.integers(lo, hi)); days = [start]
        for _ in range(int(rg.integers(8, 40))):
            nd = days[-1] + int(rg.integers(7, 45))
            if nd >= NDAYS: break
            days.append(nd)
        if len(days) < 4: continue
        usd0 = float(np.exp(rg.uniform(math.log(20), math.log(2000)))); sats = [int(usd0 / PRICE[days[0]] * 1e8)]
        for j in range(1, len(days)):
            prev, lpm = sats[-1], math.log(PRICE[days[j]] / PRICE[days[j - 1]])
            if kind == 'sats': v = prev
            elif kind == 'dollar': v = round(usd0 / PRICE[days[j]] * 1e8)
            else: v = prev if abs(lpm) < C.CALM else prev * math.exp(rg.uniform(-1, 1))
            sats.append(max(2000, int(v)))
        out.append(list(zip(days, sats)))
    return out

def build_work(series, name):
    work = os.path.join(TMP, name); part = os.path.join(work, 'parts', '0000001'); os.makedirs(part)
    files = {}; rg = np.random.default_rng(len(name))
    for s in series:
        k = bytes(rg.integers(0, 256, 8, dtype=np.uint8))
        for day, sats in s: files.setdefault(k[0], []).append(REC.pack(k, T0 + day * 86400, sats, 3))
    for b, recs in files.items(): open(os.path.join(part, f'{b:03d}.bin'), 'wb').write(b''.join(recs))
    json.dump({'kept': 1}, open(os.path.join(part, 'DONE'), 'w'))
    return work

T.VARIANTS = [(v, 8 if p == 100 else 4, s) for v, p, s in T.VARIANTS]   # fewer permutations for speed; bootstrap stays 2,000
P = C.load_price(PRICE_PATH)

def run(series, name):
    S, A = MD.assemble(build_work(series, name), P); d = MD.to_arrays(S); out = os.path.join(TMP, 'out_' + name)
    first = T.analyse(d, out, {lab: (1, 1) for lab, _, _ in T.PERIODS})
    val = json.load(open(os.path.join(out, 'validation.json')))
    gate_ok = first is None and not val['pass'] and not os.path.exists(os.path.join(out, 'results.json'))
    exp = {r_['period']: (max(1, r_['n_series']), max(1, r_['n_move'])) for r_ in val['rows']}
    return gate_ok, T.analyse(d, out, exp)

# early series hold sats, late series follow the dollar
pop = gen('sats', 500, 1, 0, DAY(2015)) + gen('dollar', 500, 2, DAY(2023), DAY(2026))
gate_ok, R = run(pop, 'switch')
check(gate_ok, 'validation gate: counts far from expected -> validation.json only, no outcome, no results.json')
check(R is not None, 'validation passes when counts match')
if R:
    B = R['variants']['base']
    print('   ', {h: (round(B[h]['point'], 2), [round(x, 2) for x in B[h]['iv']]) for h in ('H1', 'H2', 'H3')})
    check(R['decisions'] == {'H1': 'supported', 'H2': 'supported', 'H3': 'supported'}, 'switch population: H1, H2, H3 supported')
    check(R['success_class'] == 'confirmed', 'switch population: confirmed')
    check(all(R['variants'][v]['dollar_2024_26_interval_excludes_0'] for v in ('base20', 'month', 'finemove', 'inseries')), 'every sensitivity keeps the 2024-26 dollar excess')
    check(B['H1']['mde_80pct_5pct'] > 0, 'MDE reported')
    check(set(R['secondary_resets']) >= {'up', 'down', 'neither_rises_with_move_size_both_directions'}, 'secondary reset descriptives present')

pop = gen('none', 1500, 3, 0, DAY(2026))
_, R = run(pop, 'none')
if R:
    print('   ', {h: (round(R['variants']['base'][h]['point'], 2), [round(x, 2) for x in R['variants']['base'][h]['iv']]) for h in ('H1', 'H2', 'H3')})
    check(R['decisions']['H1'] != 'supported' and R['decisions']['H2'] != 'supported', 'no denomination: H1 and H2 not supported')
    check(R['success_class'] in ('contradicted', 'not confirmed at a meaningful size'), 'no denomination: not confirmed')

shutil.rmtree(TMP)
print('\np013 tests:', 'ALL PASSED' if not FAILS else f'{len(FAILS)} FAILED: ' + '; '.join(FAILS))
sys.exit(1 if FAILS else 0)
