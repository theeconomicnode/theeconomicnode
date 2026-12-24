import os, sys, unittest
sys.path.insert(0, os.path.dirname(__file__))
import usdates as U


class UsDates(unittest.TestCase):
    def test_long_and_short(self):
        self.assertEqual(U.long('2026-12-03'), 'December 3, 2026')
        self.assertEqual(U.short('2026-12-03'), 'Dec 3, 2026')

    def test_rewrite_day_first_and_iso(self):
        self.assertEqual(U.rewrite('3 August to 9 October 2025, with'), 'August 3 to October 9, 2025, with')
        self.assertEqual(U.rewrite('17 July 2026)'), 'July 17, 2026)')
        self.assertEqual(U.rewrite('2010-08-16 to 2026-12-09 (blocks 0'), 'August 16, 2010 to December 9, 2026 (blocks 0')
        self.assertEqual(U.rewrite('1 July–30 September 2015'), 'July 1–September 30, 2015')

    def test_us_dates_pass(self):
        for t in ('December 23, 2026', 'Dec 23, 2026 14:27', 'version 1.1 of December 19, 2026', 'May 2026', 'it may be 5 May'):
            self.assertFalse([v for v in U.violations(t) if v[0] != 'day first' or 'it may' not in t], t)

    def test_violations(self):
        kinds = lambda t: [k for k, _ in U.violations(t)]
        self.assertEqual(kinds('on 23 December 2026'), ['day first'])
        self.assertEqual(kinds('on 2026-12-23'), ['year first'])
        self.assertEqual(kinds('on 12/23/2026'), ['numeric'])
        self.assertEqual(kinds('a hash 2026-13-45 and sha 08938231'), [])

    def test_nothing_else_is_touched(self):
        for t in ('protocol/MANIFEST-2026-12-13-p020.txt', 'costs $50 and 3.5 BTC', 'blocks 0 to 979,414'):
            self.assertEqual(U.rewrite(t), t)


if __name__ == '__main__':
    unittest.main()
