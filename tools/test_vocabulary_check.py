import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vocabulary_check as vc

RULES, ALLOW = vc.load_vocab()
P1 = RULES['does-anyone-price-in-bitcoin']


class Vocabulary(unittest.TestCase):
    def hit(self, t): return bool(vc.hits_in(t, P1, ALLOW))

    def test_the_chart_heading_that_slipped(self):
        self.assertTrue(self.hit("In 2025, small payments were round in dollars more often than round in bitcoin"))
        self.assertTrue(self.hit("Every year since 2020, small Bitcoin payments leaned toward round dollar amounts"))
        self.assertFalse(self.hit("In 2025, small amounts were round in dollars more often than round in bitcoin"))

    def test_boundary_sentences_and_real_payment_systems_are_allowed(self):
        for t in ("Outputs, not payments, people or places.", "This is not a payment.", "Lightning payments aren't visible on the chain.",
                  "Exchanges and payment services may change.", "It says nothing about large holders, payments or motives."):
            self.assertFalse(self.hit(t), t)

    def test_other_studies_use_their_own_list(self):
        self.assertIn('which-currencies-do-bitcoin-amounts-round-to', RULES)

    def test_outreach_text_names_a_study_by_slug_or_title(self):
        t = "We found small payments round in dollars: https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/"
        self.assertTrue(vc.scan_text(t))
        self.assertFalse(vc.scan_text("Small payments are common."))   # names no study

    def test_every_live_hit_is_grandfathered_or_none(self):
        self.assertEqual([vc.fmt(h) for h in vc.scan_studies() if h[0] == 'FAIL'], [])


if __name__ == '__main__':
    unittest.main()
