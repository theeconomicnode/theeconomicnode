import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import writing_tells as wt


def rules(text, level=None):
    return {r for l, r, _, _ in wt.check_text(text) if level in (None, l)}


class WritingTells(unittest.TestCase):
    def test_flip_fails(self):
        self.assertIn('flip', rules("It's not a trend, it's a shift.", 'FAIL'))
        self.assertIn('flip', rules("It isn't about fees. It's about space.", 'FAIL'))
        self.assertIn('flip', rules("Fees rose across every size of coin in 2024. Not a cause.", 'FAIL'))

    def test_contracted_and_false_positive_cases(self):
        self.assertIn('flip', rules("It isn't a trend, it's a shift.", 'FAIL'))
        self.assertFalse(rules("Prices fell 5% in March. Not all coins fell.", 'FAIL'))
        self.assertFalse(rules("We reran the test. Instead we counted wallets.", 'FAIL'))
        self.assertIn('flip', rules("The study measured tools and procedures. Not findings.", 'FAIL'))
        self.assertEqual(len(wt.sentences("The U.S. Treasury sold bonds. Fig. 3 shows fees.")), 2)

    def test_list_of_negations_is_fine(self):
        self.assertFalse(rules("It is not an audit or a rating. It is not investment advice.", 'FAIL'))

    def test_plain_contrast_is_fine(self):
        self.assertFalse(rules("Fees rose, but not because of block size.", 'FAIL'))
        self.assertFalse(rules("Is the drop just older coins? Not settled.", 'FAIL'))
        self.assertFalse(rules("The study ran for six years. Not financial advice.", 'FAIL'))
        self.assertFalse(rules("We counted coins, not people.", 'FAIL'))

    def test_banned_words_fail(self):
        for t in ("We delve into the data.", "A seamless record.", "Here's the thing about fees.", "The truth is, fees rose."):
            self.assertIn('banned-word', rules(t, 'FAIL'), t)

    def test_filler_and_thing_warn_only(self):
        r = wt.check_text("It was really very big, just like the thing before.")
        self.assertTrue(r and all(l == 'WARN' for l, *_ in r))
        self.assertFalse(rules("Fees stayed just under $100 and just before the reset."))

    def test_trailing_modifier_and_fragments(self):
        self.assertIn('trailing-modifier', rules("We explain the method, with examples."))
        self.assertIn('trailing-modifier', rules("Why fees rose, and why."))
        self.assertIn('fragment-stack', rules("Big coins. Small coins. Fast coins. Slow coins."))
        self.assertNotIn('fragment-stack', rules("Fees fell. Blocks slowed. Nothing else changed."))

    def test_closers_and_vague(self):
        self.assertIn('closer', rules("Fees rose. That's the whole playbook."))
        self.assertIn('vague', rules("Numerous studies agree."))
        self.assertFalse(rules("We asked how many people followed the rule."))

    def test_restating_closer_and_adjective(self):
        self.assertIn('restating-closer', rules("Fees rose when blocks slowed. Blocks slowed and fees rose. Fees rose as blocks slowed down."))
        self.assertFalse(rules("Fees rose in 2024. Blocks slowed in 2022. Nothing links them yet."))
        self.assertIn('adjective-for-number', rules("The gap was huge."))
        self.assertNotIn('adjective-for-number', rules("The gap was 54 times."))


if __name__ == '__main__':
    unittest.main()
