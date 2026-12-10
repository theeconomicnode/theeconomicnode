#!/usr/bin/env python3
"""Tests for the weekly freshness check on synthetic data. No network, no real scan data.

  python3 -m unittest tools/freshness/test_freshness.py -v
"""
import datetime as dt, hashlib, json, os, shutil, sys, tempfile, textwrap, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402

# A stand-in for a frozen analysis script: share of round-dollar outputs among small simple outputs, days <= --end-day.
FROZEN = textwrap.dedent('''
    import argparse, csv, json, os
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir"); ap.add_argument("--end-day"); ap.add_argument("--end-height", type=int); ap.add_argument("--out")
    o = ap.parse_args()
    n = near = 0
    for r in csv.DictReader(open(os.path.join(o.dir, "econ_shape.csv"))):
        if r["day"] <= o.end_day and r["shape"] == "simple" and r["size"] == "small":
            n += int(r["n"]); near += int(r["usd_near"])
    share = near / n
    json.dump({"run_utc": "varies", "share": share, "n": n, "outcome": "Confirmed" if share > 0.1 else "Null",
               "end_height": o.end_height}, open(o.out, "w"))
''')
EXPORT = textwrap.dedent('''
    import argparse, csv, json, os
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir"); ap.add_argument("--results"); ap.add_argument("--end-day"); ap.add_argument("--out")
    o = ap.parse_args()
    rows = [r for r in csv.DictReader(open(os.path.join(o.dir, "econ_shape.csv"))) if r["day"] <= o.end_day]
    with open(os.path.join(o.out, "daily.csv"), "w") as f:
        f.write("day,n\\n" + "".join(f"{r['day']},{r['n']}\\n" for r in rows))
''')
REBUILD = textwrap.dedent('''
    import json, os, sys
    out = sys.argv[1]
    p = os.path.join("data", "latest", "status.json")
    through = json.load(open(p))["data_through"] if os.path.exists(p) else "none"
    open(os.path.join(out, "through.txt"), "w").write(through + "\\n")
''')
SHAPE_COLS = 'day,shape,size,btc_round_1000,n,usd_bg,usd_near\n'


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def write_run(folder, start, end, block_days, shape_rows):
    os.makedirs(folder)
    json.dump({'start': start, 'end': end, 'every': 1}, open(os.path.join(folder, 'run_info.json'), 'w'))
    open(os.path.join(folder, 'econ_block.csv'), 'w').write('day,blocks,empty,weight\n' +
                                                           ''.join(f'{d},10,0,100\n' for d in block_days))
    open(os.path.join(folder, 'econ_shape.csv'), 'w').write(SHAPE_COLS + ''.join(shape_rows))
    with open(os.path.join(folder, 'SHA256SUMS'), 'w') as f:
        for n in sorted(os.listdir(folder)):
            if n != 'SHA256SUMS':
                f.write(f'{sha(os.path.join(folder, n))}  {n}\n')


def days(a, b):
    d0, d1 = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    return [(d0 + dt.timedelta(i)).isoformat() for i in range((d1 - d0).days + 1)]


class Freshness(unittest.TestCase):
    def setUp(self):
        self.top = tempfile.mkdtemp()
        self.research = os.path.join(self.top, 'research')
        # Frozen range: through Tuesday 2026-12-08 (block 1000); the last day is split with the first refresh.
        frozen_days = days('2026-11-01', '2026-12-08')
        write_run(os.path.join(self.research, 'data', 'scan2'), 0, 1000, frozen_days,
                  [f'{d},simple,small,0,100,4,20\n' for d in frozen_days])
        os.makedirs(os.path.join(self.research, 'data', 'prices'))
        open(os.path.join(self.research, 'data', 'prices', 'price_close.json'), 'w').write('{}')
        self.study = os.path.join(self.top, 'studies', 'demo')
        for sub in ('code', 'data', 'outputs'):
            os.makedirs(os.path.join(self.study, sub))
        open(os.path.join(self.study, 'code', 'frozen.py'), 'w').write(FROZEN)
        open(os.path.join(self.study, 'code', 'export.py'), 'w').write(EXPORT)
        open(os.path.join(self.study, 'code', 'rebuild.py'), 'w').write(REBUILD)
        open(os.path.join(self.study, 'outputs', 'through.txt'), 'w').write('none\n')
        json.dump({'share': 0.2, 'n': 3800, 'outcome': 'Confirmed'}, open(os.path.join(self.study, 'data', 'confirmatory.json'), 'w'))
        self.sj = {'id': '99', 'slug': 'demo', 'title': 'Demo study', 'version': '1.0', 'freshness': {
            'script': 'code/frozen.py', 'script_sha256': sha(os.path.join(self.study, 'code', 'frozen.py')),
            'args': ['--dir', '{DIR}', '--end-day', '{END_DAY}', '--end-height', '{END_HEIGHT}', '--out', '{OUT}'],
            'tables': ['econ_shape'], 'export': 'code/export.py',
            'frozen': {'end_day': '2026-12-08', 'end_height': 1000, 'results': 'data/confirmatory.json'},
            'headline': [{'name': 'share', 'label': 'Round-dollar share', 'path': 'share',
                          'tolerance': {'relative': 0.25}, 'protocol': 'P99 freshness tolerance'}],
            'outcomes': [{'name': 'outcome', 'path': 'outcome'}]}}
        self.save()

    def tearDown(self):
        shutil.rmtree(self.top)

    def save(self):
        json.dump(self.sj, open(os.path.join(self.study, 'study.json'), 'w'))

    def refresh(self, name, start, end, a, b, near=20, extra=()):
        ds = days(a, b)
        write_run(os.path.join(self.research, 'data', 'refresh', name), start, end, ds,
                  [f'{d},simple,small,0,100,4,{near}\n' for d in ds] + list(extra))

    def run_check(self, *extra):
        rep = os.path.join(self.top, 'report.md')
        js = os.path.join(self.top, 'out.json')
        code = check.main(['--research', self.research, self.study, '--report', rep, '--json', js] + list(extra))
        return code, open(rep).read(), json.load(open(js))

    def test_no_complete_week_yet(self):
        self.refresh('2026-12-10', 1001, 1200, '2026-12-08', '2026-12-10')
        code, rep, js = self.run_check()
        self.assertEqual(code, 0)
        self.assertIn('no complete week after the frozen range', rep)

    def test_within_tolerance_and_boundary_day_summed(self):
        # Refresh through Tuesday Dec 15 (partial): last complete day Mon 14, data through Sunday Dec 13.
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15')
        runs, notes = check.chain(self.research)
        self.assertEqual([r[0] for r in runs], ['scan2', 'refresh/2026-12-15'])
        self.assertEqual(check.data_through(runs), dt.date(2026, 12, 13))
        out = os.path.join(self.top, 'merged')
        os.makedirs(out)
        check.merge('econ_shape', runs, out)
        rows = open(os.path.join(out, 'econ_shape.csv')).read().splitlines()
        self.assertEqual(rows[0], SHAPE_COLS.strip())
        self.assertIn('2026-12-08,simple,small,0,200,8,40', rows)  # split day: both runs added
        code, rep, js = self.run_check()
        self.assertEqual(code, 0, rep)
        st = js['studies'][0]['status']
        self.assertEqual(st['data_through'], '2026-12-13')
        self.assertEqual(st['block_end'], 2000)
        self.assertTrue(st['within_tolerance'])
        self.assertIn('Nothing to do', rep)
        # check mode writes nothing into the study package
        self.assertFalse(os.path.exists(os.path.join(self.study, 'data', 'latest')))

    def test_beyond_tolerance_flags_reassessment(self):
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15', near=90)
        code, rep, js = self.run_check()
        self.assertEqual(code, 2)
        self.assertEqual(js['reassessment_needed'], ['demo'])
        self.assertIn('Reassessment needed', rep)
        self.assertIn('**BEYOND**', rep)

    def test_outcome_change_flags_even_within_numeric_tolerance(self):
        self.sj['freshness']['headline'][0]['tolerance'] = {'relative': 10}
        self.save()
        self.refresh('2026-12-15', 1001, 2000, '2026-12-09', '2026-12-15', near=0,
                     extra=[f'{d},simple,small,0,100000,0,0\n' for d in ['2026-12-10']])
        code, rep, js = self.run_check()
        self.assertEqual(code, 2)
        self.assertIn('**CHANGED**', rep)

    def test_changed_frozen_script_is_refused(self):
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15')
        with open(os.path.join(self.study, 'code', 'frozen.py'), 'a') as f:
            f.write('\n# edited\n')
        code, rep, js = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn('frozen code may never change', rep)

    def test_gap_stops_the_chain(self):
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15')
        self.refresh('2026-12-22', 2050, 3000, '2026-12-15', '2026-12-22')
        runs, notes = check.chain(self.research)
        self.assertEqual(runs[-1][3], 2000)
        self.assertTrue(any('expected 2001' in n for n in notes))

    def test_tampered_data_is_refused(self):
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15')
        with open(os.path.join(self.research, 'data', 'refresh', '2026-12-15', 'econ_shape.csv'), 'a') as f:
            f.write('2026-12-12,simple,small,0,5,0,5\n')
        with self.assertRaises(check.Fail):
            check.chain(self.research)

    def test_apply_writes_latest_and_rebuilds(self):
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15')
        code, rep, js = self.run_check('--apply')
        self.assertEqual(code, 0, rep)
        latest = os.path.join(self.study, 'data', 'latest')
        self.assertEqual(sorted(os.listdir(latest)), ['daily.csv', 'results.json', 'status.json'])
        self.assertNotIn('run_utc', open(os.path.join(latest, 'results.json')).read())
        self.assertEqual(open(os.path.join(self.study, 'outputs', 'through.txt')).read(), '2026-12-13\n')

    def test_apply_refuses_non_aggregate_export(self):
        self.refresh('2026-12-15', 1001, 2000, '2026-12-08', '2026-12-15')
        open(os.path.join(self.study, 'code', 'export.py'), 'a').write(
            '\nopen(os.path.join(o.out, "x.csv"), "w").write("txid\\n" + "ab" * 32 + "\\n")\n')
        code, rep, js = self.run_check('--apply')
        self.assertEqual(code, 1)
        self.assertIn('not purely aggregate', rep)
        self.assertFalse(os.path.exists(os.path.join(self.study, 'data', 'latest')))


if __name__ == '__main__':
    unittest.main()
