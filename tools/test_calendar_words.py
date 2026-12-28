import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calendar_words as cw


class Calendar(unittest.TestCase):
    def test_bare_calendar_words_hit(self):
        for t in ("Small coins are now spent more often.", "Fine steps led on all days last full year.", "Lately the gap has shrunk.", "Today about 1 in 10 coins cost more."):
            self.assertTrue(cw.hits_in(t), t)

    def test_named_period_passes(self):
        for t in ("Lately, in 2025-26, the gap has shrunk.", "Since 2015, round amounts fell.", "In 2025 small coins are now rarer than in March 2020."):
            self.assertFalse(cw.hits_in(t), t)

    def test_may_the_verb_is_not_a_month(self):
        self.assertTrue(cw.hits_in('Coins may now be spent more often.'))

    def test_because_since_and_metadata_pass(self):
        self.assertFalse(cw.hits_in("Only a hint, since the chain shows amounts, not intentions."))
        self.assertFalse(cw.hits_in('id = "one-in-ten-today"'))

    def test_every_live_hit_is_grandfathered(self):
        self.assertEqual([cw.fmt(h) for h in cw.scan() if h[0] == 'FAIL'], [])


if __name__ == '__main__':
    unittest.main()
