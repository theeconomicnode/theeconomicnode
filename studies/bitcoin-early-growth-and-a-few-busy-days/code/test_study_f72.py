#!/usr/bin/env python3
"""Synthetic tests of study_f72.py: the edge cases of process/freeze-readiness.md section 3, for the primary and every sensitivity.
Run: python3 -I tools/pF72/test_study_f72.py"""
import datetime as dt, importlib.util, os, random, statistics, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('s', os.path.join(HERE, 'study_f72.py'))
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
DAYS = S.calendar(); I = {d: i for i, d in enumerate(DAYS)}
W2, W3 = I[S.W2_START], I[S.W3_START]
SENS = ('S1_2x', 'S2_5x', 'S3_clean_median', 'S4_two_sided', 'S5_from_12_oct', 'S6_no_rule')


def run(pay, days=DAYS, **k):
    hours = [[p] + [0] * 23 for p in pay]
    return S.analyse(days, [1] * len(pay), pay, hours, **k)


def base(lo=10, hi=100):
    return [0] * W2 + [lo] * (W3 - W2) + [hi] * (len(DAYS) - W3)


class T(unittest.TestCase):
    def complete(self, r):
        self.assertIn('outcome', r['primary'])
        for s in SENS: self.assertTrue(s in r['sensitivity'] or s in r['errors'], s)

    def test_known_answer(self):
        p = base(); p[W3 + 100] = 100 * (len(DAYS) - W3)             # one day a bit larger than all other W3 days together
        r = run(p); self.complete(r)
        n = len(DAYS) - W3
        # the step at W3 itself is flagged until the trailing median catches up: 14 days (median 10, then 55 on the 15th day)
        self.assertEqual(r['primary']['burst_days_w3'], 15)
        self.assertAlmostEqual(r['primary']['C'], (100 * n + 1400) / (100 * n + 100 * (n - 1)))
        self.assertAlmostEqual(r['primary']['R'], 10)
        self.assertEqual(r['primary']['outcome'], 'O1')
        self.assertEqual(r['sensitivity']['S6_no_rule']['median_ratio'], 10)

    def test_zero_window(self):
        for lo, hi in ((0, 100), (10, 0), (0, 0)):
            r = run(base(lo, hi)); self.complete(r)
            self.assertEqual(r['primary']['outcome'], 'O5'); self.assertIn('error', r['primary'])
            for s in SENS[:5]: self.assertEqual(r['sensitivity'][s]['outcome'], 'O5')
        # transactions only on burst days in W2: other days hold 0, R undefined, recorded
        p = base(0, 100); p[W2 + 50] = 500
        self.assertIn('denominator is 0', run(p)['primary']['error'])

    def test_empty_window(self):
        days = DAYS[W3:]                                               # W2 has no day at all
        r = run([100] * len(days), days); self.complete(r)
        self.assertEqual(r['primary']['outcome'], 'O5'); self.assertIn('S6_no_rule', r['errors'])

    def test_early_chain(self):
        p = base(); p[0] = 99; p[1] = 100; p[5] = 5000                 # first days: fewer than 28 before, median 99 then small
        med = S.trailing(p); self.assertEqual(med[:4], [0, 99, 99.5, 99])
        f = S.flag(p, med, 3)
        self.assertEqual([i for i in range(W2) if f[i]], [5])
        p[0] = 100; self.assertTrue(S.flag(p, S.trailing(p), 3)[0])    # median 0: only the floor of 100 decides
        for i in range(400): self.assertEqual(S.trailing(p)[i] if i % 37 == 0 else 0, (statistics.median(p[max(0, i - 28):i]) if i else 0) if i % 37 == 0 else 0)

    def test_variable_blocks_per_day(self):
        rnd = random.Random(1); rows, want = [], [0] * len(DAYS); nb = [0] * len(DAYS)
        t0 = S.END_TS - 86400 * len(DAYS)
        for i in range(len(DAYS)):
            for _ in range(rnd.choice([0, 1, 150, 700]) if i > 480 else rnd.choice([0, 1, 90])):
                x = rnd.randint(0, 3); rows.append((t0 + 86400 * i + rnd.randrange(86400), x)); want[i] += x; nb[i] += 1
        rnd.shuffle(rows)                                              # header times out of order change nothing
        b, p, h = S.daily(rows, DAYS); self.assertEqual((b, p), (nb, want)); self.assertEqual([sum(x) for x in h], p)
        self.assertEqual(S.daily([(S.END_TS + 60, 7)], DAYS)[1][-1], 7)  # a clock past the end counts on the last day
        r = S.analyse(DAYS, b, p, h); self.complete(r)
        self.assertEqual(sum(x[2] for x in r['tables']['months']), len(rows))

    def test_missing_days(self):
        p = base(); i = W3 + 120; p[i:i + 3] = [0, 0, 0]
        self.assertEqual(S.trailing(p)[i + 3], 100)
        p[i:i + 15] = [0] * 15                                         # 15 empty days of 28: they count as 0, median 0
        self.assertEqual(S.trailing(p)[i + 15], 0); self.assertTrue(S.flag(p, S.trailing(p), 3)[i + 15]); self.complete(run(p))

    def test_single_block_day(self):
        p = base(); p[W3 + 100] = 300                                  # exactly 3 x 100: ">=" includes it
        r = run(p); self.assertIn([str(DAYS[W3 + 100]), 300, 100.0, 100.0, 'yes'], r['tables']['burst_days'])
        p[W3 + 100] = 299; self.assertNotIn(str(DAYS[W3 + 100]), [x[0] for x in run(p)['tables']['burst_days']])

    def test_extreme_values(self):
        p = base(); p[W3 + 100] = 10 ** 7
        r = run(p); self.complete(r)
        for s in SENS[:5]: self.assertGreater(r['sensitivity'][s]['C'], .99)
        self.assertEqual(r['sensitivity']['S6_no_rule']['days_holding_half_of_w3'], 1)
        self.assertEqual(S.trailing(p)[W3 + 101], 100)                 # a spike does not hide the next day

    def test_rows_differ_as_defined(self):
        p = base(10, 10)
        for i in range(W3 + 60, len(DAYS)): p[i] = 100                 # a lasting rise, 10 to 100
        r = run(p)
        self.assertEqual(r['primary']['burst_days_w3'], 14); self.assertEqual(r['sensitivity']['S4_two_sided']['burst_days_w3'], 0)
        self.assertEqual(r['sensitivity']['S3_clean_median']['burst_days_w3'], 28); self.assertEqual(r['sensitivity']['S3_clean_median']['undefined_days'], 1)
        e = [[*map(str, x[:2]), x[2]] for x in S.episodes(DAYS, p, [i in (3, 4, 6) for i in range(len(p))])]
        self.assertEqual(e, [['2009-01-06', '2009-01-07', 2], ['2009-01-09', '2009-01-09', 1]])

    def test_sensitivity_failure_isolated(self):
        def boom(): raise ZeroDivisionError('planted')
        p = base(); good = run(p)
        for s in SENS:
            bad = run(p, order={s: boom})
            self.assertEqual(bad['primary'], good['primary']); self.assertEqual(bad['tables'], good['tables']); self.assertIn(s, bad['errors'])
            self.assertEqual({k: v for k, v in good['sensitivity'].items() if k != s}, bad['sensitivity'])

    def test_exactly_half_is_not_most(self):
        p = [0] * W2 + [10] * (W3 - W2) + [0] * (len(DAYS) - W3)
        for i in range(W3 + 100, W3 + 110): p[i] = 50                  # 500 on other days (below the floor), then one day of 500
        p[W3 + 150] = 500; r = run(p)['primary']
        self.assertEqual((r['C'], r['burst_days_w3'], r['outcome']), (.5, 1, 'O4'))
        p[W3 + 150] = 501; self.assertEqual(run(p)['primary']['outcome'], 'O2')

    def test_late_blocks(self):
        self.assertEqual(S.late([(S.END_TS - 1, 5), (S.END_TS, 20), (S.END_TS + 9, 3)]), {'late_blocks': 2, 'late_transactions': 23})
        self.assertEqual(S.daily([(S.END_TS + 9, 3)], DAYS)[2][-1][23], 3)

    def test_blanks(self):
        self.assertEqual([S.blank(x) for x in (0, 1, 9, 10)], [0, '', '', 10])
        self.assertEqual([S.share(*x) for x in ((None, 50), (5, 50), (25, 50), (3, 0), (0, 50))], ['', '', 50.0, '', 0.0])
        t = S.table([('u', range(3))], [1] * 3, [2, 3, 100], [False, False, True]); self.assertEqual(t, [['u', 3, 3, 105, 1, 100, '']])


if __name__ == '__main__':
    unittest.main()
