"""Shared helpers for the F95 / F96 confirmation parts (tools/pF95_96/scan_f95_f96.py)."""
import datetime as dt, glob, gzip, json, os

def load_days(parts, d0=None, d1=None, keep=None, held_only=False):
    """day -> part; keep: field names to keep (saves memory), None = all; held_only: drop discovery keys in kept dicts"""
    D = {}
    for f in sorted(glob.glob(os.path.join(parts, 'day_*.json.gz'))):
        day = os.path.basename(f)[4:14]
        if (d0 and day < d0) or (d1 and day > d1): continue
        with gzip.open(f, 'rt') as fh: r = json.load(fh)
        if keep: r = {k: r[k] for k in ('day',) + tuple(keep)}
        if held_only:
            for k in keep or ():
                if isinstance(r[k], dict): r[k] = {kk: v for kk, v in r[k].items() if kk.startswith('held|')}
        D[r['day']] = r
    return D

def d(s): return dt.date.fromisoformat(s)
def day_range(a, b):
    a, b = (d(a) if isinstance(a, str) else a), (d(b) if isinstance(b, str) else b)
    return [(a + dt.timedelta(k)).isoformat() for k in range((b - a).days + 1)]

def block_bootstrap_days(n_days, rng, block=28):
    """moving-block bootstrap of day positions 0..n_days-1 (overlapping blocks of `block` days starting anywhere in the
    era, never crossing its end; drawn with replacement until n_days are reached; the last block cut to fit)."""
    import numpy as np
    if n_days <= block:
        return np.arange(n_days)
    starts = rng.integers(0, n_days - block + 1, size=n_days // block + 1)
    idx = np.concatenate([np.arange(s, s + block) for s in starts])
    return idx[:n_days]
