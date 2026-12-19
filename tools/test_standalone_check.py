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


class Dec19Audit(unittest.TestCase):
    """False positives and misses found by the December 19, 2026 audit of the checks."""
    def warns(self, field, text, **kw):
        return [m for l, m in sc.check_text(field, text, **kw) if l == 'WARN']

    def test_named_noun_phrase_and_same_sentence_action_pass(self):
        self.assertFalse(fails('title', "The gap between big and small bitcoin coins narrowed"))
        self.assertFalse(fails('title', "The same bitcoin amounts kept coming back"))
        self.assertTrue(self.warns('title', "The same bitcoin amounts kept coming back"))
        self.assertFalse(fails('finding_sentence', "Miners could slow blocks to ease the reset, but in 2009-2026 we found no sign they did so."))

    def test_review_findings(self):
        self.assertFalse(fails('finding_sentence', "No pool, in 2009-2026, held back blocks."))
        self.assertTrue(fails('finding_sentence', "Up to the 2024 halving, one large pool did it every week."))

    def test_short_answer_bare_answer(self):
        self.assertTrue(fails('short_answer', "Yes, strongly: when blocks came 10% slower, fee rates were 36% higher."))
        self.assertTrue(fails('short_answer', "Small coins, yes: they were spent more often."))
        self.assertTrue(fails('short_answer', "Mostly the US dollar. Under $10,000, about 2.7 in 100 amounts were round."))
        self.assertFalse(fails('short_answer', "Yes, strongly: fee rates were higher.", strict_short=False))
        self.assertFalse(fails('short_answer', "From 2016 to 2024, when Bitcoin blocks came 10% slower, the typical fee rate was about 36% higher."))

    def test_present_tense_rule_warns(self):
        self.assertTrue(self.warns('title', "When fees rise, Bitcoin clean-ups get smaller"))
        self.assertFalse(self.warns('title', "When fees rose, Bitcoin clean-ups got smaller"))
        self.assertFalse(self.warns('title', "Do Bitcoin users consolidate less when fees are high?".replace('users', 'coins')))

    def test_private_names_and_people_warn(self):
        self.assertTrue(self.warns('finding_sentence', "In 2015-2018, extra spending at six blocks had shrunk to a seventh on our main measure."))
        self.assertTrue(self.warns('reader_question', "When Bitcoin fees rise, do people tidy up their coins less often?"))
        self.assertFalse(self.warns('finding_sentence', "In 2016-2024, fee rates were 36% higher when Bitcoin blocks came 10% slower."))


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


    def test_text_past_edge_and_other_typeface_fail(self):
        F = 'font-family="Inter, system-ui, sans-serif"'
        ok = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><text x="560" y="10" text-anchor="middle" {F} font-size="13">+50%</text></svg>'
        past = ok.replace('+50%', '+200%').replace('x="560"', 'x="580"')
        serif = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><text x="100" y="10" font-size="13">0.2%</text></svg>'
        broken = ok.replace('text-anchor', 'text\u2212anchor')
        self.assertEqual(sc.check_mechanics(ok), [])
        self.assertTrue(any('edge' in m for l, m in sc.check_mechanics(past)))
        self.assertTrue(any('Inter' in m for l, m in sc.check_mechanics(serif)))
        self.assertTrue(any('XML' in m for l, m in sc.check_mechanics(broken)))

    def test_tspan_lines_are_measured_one_by_one(self):
        F = 'font-family="Inter, system-ui, sans-serif"'
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><text x="16" y="30" {F} font-size="22">'
               '<tspan x="16">Repeated bitcoin amounts stay fixed</tspan><tspan x="16" dy="27">in bitcoin less often than before</tspan></text></svg>')
        self.assertEqual(sc.check_mechanics(svg), [])

    def test_shorthand_ranges_and_points_in_labels(self):
        svg = ('<svg viewBox="0 0 600 428"><text font-size="22">Bitcoin clean-ups got smaller</text><text font-size="14">Change per doubling of fees</text>'
               '<text font-size="13">2015-19: -2.8% (-6.3% to +1.6%)</text><text font-size="13">2020-22: -0.4% (-2.5% to +1.7%)</text>'
               '<text font-size="13">2023-26: -1.3% (-4.6% to +2.2%)</text><text font-size="13">dashed: the bar set in advance, in points</text>'
               '<text font-size="13">Bitcoin. Source: The Economic Node.</text></svg>')
        r = sc.check_chart(svg)
        self.assertTrue(any(l == 'FAIL' and 'the bar' in m for l, m in r))
        self.assertTrue(any('set in advance' in m for l, m in r))
        self.assertTrue(any('write out a range' in m for l, m in r))
        self.assertTrue(any('percentage points' in m for l, m in r))


class PageOnly(unittest.TestCase):
    def test_page_only_chart_skips_standalone_text_but_cannot_be_key(self):
        import json, tempfile
        d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'outputs'))
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" font-family="Inter, system-ui, sans-serif"><text x="16" y="30" font-size="22">Main test vs the bar</text></svg>'
        open(os.path.join(d, 'outputs', 'm.svg'), 'w').write(svg)
        sj = {'date': '2026-12-20', 'charts': [{'file': 'm.svg', 'page_only': True, 'caption': 'Bitcoin fee check', 'alt': 'Bitcoin fee check chart'}]}
        json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
        self.assertEqual(sc.check_charts(d), [])
        sj['key_chart'] = {'file': 'm.svg'}
        json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
        self.assertTrue(any('key chart' in m for l, m in sc.check_charts(d)))


if __name__ == '__main__':
    unittest.main()
