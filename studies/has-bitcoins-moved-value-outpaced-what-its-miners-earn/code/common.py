"""Shared loader for the F12 / F121 confirmation parts (tools/pF12_121/scan_f12_f121.py)."""
import datetime as dt, glob, gzip, json, os

def load_days(parts):
    D = {}
    for f in sorted(glob.glob(os.path.join(parts, 'day_*.json.gz'))):
        with gzip.open(f, 'rt') as fh: r = json.load(fh)
        D[r['day']] = r
    return D

def d(s): return dt.date.fromisoformat(s)
def ds(x): return x.isoformat()
def day_range(a, b):
    """inclusive list of ISO days from a to b (dates or strings)."""
    a, b = (d(a) if isinstance(a, str) else a), (d(b) if isinstance(b, str) else b)
    return [ds(a + dt.timedelta(k)) for k in range((b - a).days + 1)]
def shift(s, k): return ds(d(s) + dt.timedelta(k))

HALVINGS = {'2012': '2012-11-28', '2016': '2016-07-09', '2020': '2020-05-11', '2024': '2024-04-20'}
