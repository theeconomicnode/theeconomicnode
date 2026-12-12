#!/usr/bin/env python3
"""#160 structural-stability add-on (protocol: gates/study-160/09-structural-break-protocol-DRAFT.md, approved Dec 11 2026 23:25Z).
Usage: break_test.py PRICE_JSON END_DATE OUT_JSON [--power-only]
Weekly (Sunday) residual = log10 close - 2019 line. Nulls fitted on 2010-08..2019-12 only. Seed fixed."""
import json, sys, math, datetime as dt
import numpy as np
A, B = -17.01593313, 5.84509376; G = dt.date(2009, 1, 3); LOW = -0.372
SEED = 160; NSIM = 10000; BLOCK = 13
def load(path, end):
    j = json.load(open(path)); d0 = dt.date(2009, 1, 1); st = j.get('start', 0) or 0
    P = {d0 + dt.timedelta(days=st + i): v for i, v in enumerate(j['data']) if v}
    days = sorted(d for d in P if d.weekday() == 6 and dt.date(2010, 8, 16) <= d <= end)
    r = np.array([math.log10(P[d]) - (A + B * math.log10((d - G).days)) for d in days]); return days, r
def stats(path, weeks):  # path over evaluation weeks (2020-01 onward)
    roll = np.convolve(path, np.ones(13) / 13, 'valid'); s1 = roll.min()
    below = path < LOW; run = best = 0
    for b in below: run = run + 1 if b else 0; best = max(best, run)
    s3 = path[weeks >= dt.date(2024, 1, 1)].mean(); return s1, best, s3
def main():
    price, end, out = sys.argv[1], dt.date.fromisoformat(sys.argv[2]), sys.argv[3]; power_only = '--power-only' in sys.argv
    days, r = load(price, end); days = np.array(days); pre = days < dt.date(2020, 1, 1)
    x, y = r[pre][:-1], r[pre][1:]; phi, c = np.polyfit(x, y, 1); mu = c / (1 - phi); e = y - (c + phi * x); sig = e.std(ddof=2)
    ev = days[~pre]; T = len(ev); r0 = r[pre][-1]; rng = np.random.default_rng(SEED)
    def sim(kind, scale=1.0, shift=None):
        S = []
        for _ in range(NSIM):
            if kind == 'N1': inn = rng.normal(0, sig, T)
            else:
                k = math.ceil(T / BLOCK); starts = rng.integers(0, len(e) - BLOCK, k)
                inn = np.concatenate([e[s:s + BLOCK] for s in starts])[:T] * scale
            p = np.empty(T); prev = r0
            for t in range(T):
                m = mu + (shift if shift is not None and ev[t] >= dt.date(2025, 1, 1) else 0.0)
                prev = m + phi * (prev - m) + inn[t]; p[t] = prev
            S.append(stats(p, ev))
        return np.array(S)
    res = {'fit_pre2020': {'phi': phi, 'mean': mu, 'sigma': sig, 'weeks': int(pre.sum())}, 'eval_weeks': T, 'end': str(end),
           'effective_obs': T * (1 - phi) / (1 + phi)}
    n2 = sim('N2'); q1, q3 = np.quantile(n2[:, 0], .05), np.quantile(n2[:, 2], .05)
    res['power_N2'] = {}
    for d in (-0.15, -0.30):
        sp = sim('N2', shift=d); res['power_N2'][str(d)] = float(np.mean((sp[:, 0] <= q1) & (sp[:, 2] <= q3)))
    if not power_only:
        obs = stats(r[~pre], ev); res['observed'] = {'S1': obs[0], 'S2_weeks': obs[1], 'S3': obs[2]}
        post_e = np.diff(r[~pre]) - 0  # crude: AR innovations on post data with pre phi
        post_inn = r[~pre][1:] - (mu + phi * (r[~pre][:-1] - mu)); scale = post_inn.std(ddof=1) / sig
        res['N3_scale'] = scale
        P = {}
        for nm, S in (('N1', sim('N1')), ('N2', n2), ('N3', sim('N3', scale=scale))):
            P[nm] = {'S1': float(np.mean(S[:, 0] <= obs[0])), 'S2': float(np.mean(S[:, 1] >= obs[1])), 'S3': float(np.mean(S[:, 2] <= obs[2]))}
        res['p'] = P
        inc = all(P[n]['S1'] < .05 and P[n]['S3'] < .05 for n in P); notinc = all(P['N2'][s] > .10 for s in ('S1', 'S2', 'S3'))
        cls = 'inconsistent with the pre-2020 process' if inc else ('not inconsistent' if notinc else 'inconclusive')
        if cls == 'not inconsistent' and res['power_N2']['-0.3'] < 0.5: cls = 'could not tell'
        res['class'] = cls
    json.dump(res, open(out, 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
main()
