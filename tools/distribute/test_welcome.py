"""Tests for welcome.py (the welcome email for new subscribers)."""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import welcome as w  # noqa: E402


class WelcomeTest(unittest.TestCase):
    def test_email_passes(self):
        self.assertEqual(w.check(), [])

    def test_must_link_start_here(self):
        s, b = w.load()
        self.assertTrue(any('Start here' in e for e in w.check(s, b.replace(w.START, 'https://theeconomicnode.com/research/'))))

    def test_no_explorer_link_yet(self):
        s, b = w.load()
        self.assertTrue(any('explorer' in e for e in w.check(s, b + '\n[Map](https://theeconomicnode.com/explore/)\n')))

    def test_price_prediction_claim_refused(self):
        s, b = w.load()
        self.assertTrue(w.check(s, b + '\nOur price prediction for 2027 is inside.\n'))

    def test_founder_never_named(self):
        s, b = w.load()
        self.assertTrue(any('founder' in e for e in w.check(s, b + '\nOur founder reads every reply.\n')))


if __name__ == '__main__':
    unittest.main()
