#!/usr/bin/env python3
"""
outcome_label_check.py: an outcome label comes from the tests table (founder, December 28, 2026, triage pattern 6: "confirmed"
on mixed results, F17, #154, F113).

A study that carries the label `finding_type` "confirmed" or "confirmed-narrower" must declare its tests set in advance in
study.json `preset_tests`: [{"id": "T2", "met": true}, {"id": "T3", "met": false}], copied from the tests table
(outputs/tests.*, protocol outcome rule). Then:
  * "confirmed" needs every preset test met; "confirmed-narrower" needs at least one met and the not-met ones named in
    `outcome` (their ids appear there); otherwise the label must be "mixed" or "not confirmed".
  * a test id listed in preset_tests must appear in the study's tests output when one exists (the declaration cannot invent a test).
New studies (from 2026-12-28) fail without a declaration or on a mismatch; older studies warn.
  python3 tools/outcome_label_check.py [studies/<slug> ...]
"""
import glob, json, os, re, sys

FROM = '2026-12-28'


def check_study(d):
    try: sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
    except Exception: return []
    ft = str(sj.get('finding_type') or '').lower()
    if not ft.startswith('confirmed'): return []
    lvl = 'FAIL' if str(sj.get('date') or '') >= FROM else 'WARN'
    pt = sj.get('preset_tests')
    if not pt:
        return [(lvl, f'finding_type "{ft}" needs study.json preset_tests (each test set in advance, met true or false, from the tests table) so the label can be checked')]
    out = []
    if not isinstance(pt, list) or not all(isinstance(t, dict) and t.get('id') for t in pt):
        return [(lvl, 'preset_tests must be a list of {"id": ..., "met": true|false}')]
    met = [t for t in pt if t.get('met')]; not_met = [t for t in pt if not t.get('met')]
    if ft == 'confirmed' and not_met:
        out.append((lvl, 'finding_type "confirmed" but ' + ', '.join(t['id'] for t in not_met) + ' were not met; use "confirmed-narrower" (and name them in outcome) or "mixed"'))
    if ft == 'confirmed-narrower':
        if not met: out.append((lvl, 'finding_type "confirmed-narrower" but no preset test was met'))
        miss = [t['id'] for t in not_met if not re.search(r'\b' + re.escape(t['id']) + r'\b', str(sj.get('outcome') or ''))]
        if miss: out.append((lvl, 'finding_type "confirmed-narrower": the outcome text does not name the tests not met (' + ', '.join(miss) + ')'))
    tests = ''
    for p in glob.glob(os.path.join(d, 'outputs', 'tests.*')): tests += open(p, encoding='utf-8', errors='ignore').read()
    if tests:
        for t in pt:
            if not re.search(r'\b' + re.escape(t['id']) + r'\b', tests): out.append((lvl, f'preset test {t["id"]} is not in the tests output'))
    return out


if __name__ == '__main__':
    bad = 0
    for d in sys.argv[1:] or sorted(os.path.dirname(p) for p in glob.glob('studies/*/study.json')):
        for lvl, msg in check_study(d):
            print(f'{lvl} {os.path.basename(d)}: {msg}'); bad += lvl == 'FAIL'
    sys.exit(1 if bad else 0)
