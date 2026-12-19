import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import standalone_check as sc


def fails(field, text, **kw):
    return [m for l, m in sc.check_text(field, text, **kw) if l == 'FAIL']


class Standalone(unittest.TestCase):
    def test_miners_sentence_fails_then_passes(self):
        old = "Across 235 two-week periods since 2009, we found no sign that miners did it together: blocks did not meaningfully slow."
        new = "In 235 two-week periods since 2009, we found no sign miners together made the next difficulty reset easier: blocks did not meaningfully slow."
        self.assertTrue(fails('finding_sentence', old))
        self.assertFalse(fails('finding_sentence', new))

    def test_action_named_by_earlier_sentence_is_fine(self):
        self.assertFalse(fails('summary', "A pool may leave block space unused. One pool doing it might not show up."))

    def test_opening_pronoun_fails(self):
        self.assertTrue(fails('finding_sentence', "It rose by 36% in 2016-2024."))
        self.assertTrue(fails('finding_sentence', "The gap narrowed from 54x to 6.5x."))
        self.assertFalse(fails('finding_sentence', "In 2016-2024, fee rates were 36% higher when blocks came slower."))

    def test_headline_rule_fails_unless_past_tense_or_causal_design(self):
        self.assertTrue(fails('title', "When bitcoin blocks come slower, fees rise"))
        self.assertFalse(fails('title', "When bitcoin blocks came slower, fees were higher"))
        self.assertFalse(fails('title', "When bitcoin blocks come slower, fees rise", causal=True))
        self.assertFalse(fails('title', "Do bitcoin fees rise when blocks come slower?"))

    def test_scope_warns(self):
        w = [m for l, m in sc.check_text('finding_sentence', "Dollars lead bitcoin among small outputs.") if l == 'WARN']
        self.assertTrue(w)


class Charts(unittest.TestCase):
    SVG = ('<svg viewBox="0 0 600 428"><text font-size="22">%s</text><text font-size="14">%s</text><text font-size="13">Periods 16-485. Source: The Economic Node.</text></svg>')

    def test_missing_subject_and_pointing_title_fail(self):
        f = [m for l, m in sc.check_chart(self.SVG % ('Both tests land well short of the bar', 'Each estimate as a share of the smallest effect'), 'c.svg')]
        self.assertTrue(any('Bitcoin' in m for m in f)); self.assertTrue(any('refers to' in m for m in f))

    def test_standalone_chart_passes(self):
        self.assertEqual(sc.check_chart(self.SVG % ('Small bitcoin coins are spent more often than large ones', 'Bitcoin coins spent per year, by coin size, 2014 to 2026'), 'c.svg'), [])

    def test_cut_off_line_fails(self):
        long = 'x' * 120
        svg = '<svg viewBox="0 0 600 428"><text font-size="22">A bitcoin finding</text><text font-size="14">Bitcoin subtitle</text><text font-size="13">%s Source</text></svg>' % long
        self.assertTrue(any('cut off' in m for l, m in sc.check_chart(svg)))


if __name__ == '__main__':
    unittest.main()
