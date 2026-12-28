#!/usr/bin/env python3
"""audit_prevout_f96.py: post-run audit of missing previous-output data in the F96 held-out day parts (founder, Dec 20,
2026, v4 review item 3). Changes no result; reads the day parts the frozen run already read and counts, per era and BTC
band, the held-out inputs whose previous output carried no script type (key type "None", which is how scan_f95_f96.py
records an input whose prevout was missing: value 0, band "<0.01", arrangement "other"), and the inputs under keys whose summed value is 0 (a lower count of zero-value inputs).
Reports these for single-input spends (the primary population) and for all inputs, plus the primary H1 point ratio
recomputed with the untyped inputs left out of every band's denominator (a bound on their effect; decides nothing).

Usage: python3 -I audit_prevout_f96.py --parts DIR --out prevout_audit_f96.json
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_days, day_range  # noqa: E402
import study_f96 as sf  # noqa: E402  (frozen constants only: eras, bands, multisig labels)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--parts', required=True); ap.add_argument('--out', required=True)
    o = ap.parse_args()
    if os.path.exists(o.out):
        sys.exit('refusing: --out exists; outputs are never overwritten')
    D = load_days(o.parts, sf.D0, sf.D1, keep=('F96',), held_only=True)
    out = {'what': __doc__.split('\n\n')[0], 'zero_value_keys_note': 'inputs under keys whose summed value is 0; the parts do '
           'not count zero-value inputs one by one, so a typed zero-value input that shares a key with a non-zero one is not counted', 'range': [sf.D0, sf.D1], 'days_read': len(D), 'eras': {}}
    for e, (a, b) in sf.ERAS.items():
        cells = {}
        for pop in ('single_input', 'all_inputs'):
            c = {band: {'inputs': 0, 'untyped': 0, 'zero_value_keys': 0, 'numerator': 0} for band in sf.BTC_BANDS}
            for day in day_range(a, b):
                r = D.get(day)
                if not r: continue
                for k, (n, s) in r['F96'].items():
                    st, nic, basis, band, typ, arr = k.split('|')
                    if st != 'held' or basis != 'btc' or band not in c: continue
                    if pop == 'single_input' and nic != '1': continue
                    x = c[band]; x['inputs'] += n
                    if typ == 'None': x['untyped'] += n
                    if s == 0: x['zero_value_keys'] += n
                    if arr in sf.MS_ALL: x['numerator'] += n
            for x in c.values():
                x['untyped_share'] = x['untyped'] / x['inputs'] if x['inputs'] else None
            cells[pop] = c
        p = cells['single_input']
        def share(band, drop):
            x = p[band]; den = x['inputs'] - (x['untyped'] if drop else 0)
            return x['numerator'] / den if den else None
        lo, mid = sf.BTC_BANDS[0], sf.BTC_BANDS[2]
        def ratio(drop):
            m, l = share(mid, drop), share(lo, drop)
            return m / l if m is not None and l else None
        r_all, r_drop = ratio(False), ratio(True)
        cells['primary_h1_ratio'] = {'as_run': r_all, 'untyped_left_out': r_drop}
        out['eras'][e] = cells
    json.dump(out, open(o.out, 'w'), indent=1)
    for e, c in out['eras'].items():
        u = sum(x['untyped'] for x in c['all_inputs'].values()); n = sum(x['inputs'] for x in c['all_inputs'].values())
        print(e, 'untyped inputs:', u, 'of', n, '| H1 as run', c['primary_h1_ratio']['as_run'],
              'untyped left out', c['primary_h1_ratio']['untyped_left_out'])


if __name__ == '__main__':
    main()
