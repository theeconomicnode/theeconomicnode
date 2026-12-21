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


class ChartAuditRules(unittest.TestCase):
    """Chart rules from the December 20, 2026 chart audit: all warnings."""
    HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" font-family="Inter, system-ui, sans-serif">'
            '<rect width="600" height="400" fill="#ffffff"/><text x="16" y="34" font-size="22">%s</text>'
            '<text x="16" y="60" font-size="16">Bitcoin fee rates, 2016 to 2024</text>')
    FOOT = '<text x="16" y="390" font-size="13">Source: The Economic Node.</text></svg>'

    def svg(self, body, title='Bitcoin fees were 36% higher'):
        return self.HEAD % title + body + self.FOOT

    def ticks(self, labels, y=380):
        return ''.join(f'<text x="{100 + 100 * i}" y="{y}" font-size="13" text-anchor="middle">{t}</text>' for i, t in enumerate(labels))

    def test_reversed_axis_and_note(self):
        self.assertEqual(sc.reversed_axes(self.svg(self.ticks(['+20%', '+10%', '0', '−10%', '−20%']))), ['across'])
        self.assertEqual(sc.reversed_axes(self.svg(self.ticks(['−20%', '−10%', '0', '+10%', '+20%']))), [])
        self.assertEqual(sc.reversed_axes(self.svg(self.ticks(['2013–16', '2017–20', '2021–24']))), [])
        col = lambda vals: ''.join(f'<text x="48" y="{100 + 50 * i}" font-size="13" text-anchor="end">{v}</text>' for i, v in enumerate(vals))
        self.assertEqual(sc.reversed_axes(self.svg(col(['0', '10', '20']))), ['up'])
        self.assertEqual(sc.reversed_axes(self.svg(col(['20', '10', '0']))), [])
        self.assertEqual(sc.reversed_axes(self.svg(col(['2014', '2015', '2016']))), [])   # a column of years reads downwards
        r = sc.check_direction(self.svg('<text x="16" y="80" font-size="13">Blocks per day (fewer to the right)</text>'))
        self.assertTrue(any(l == 'WARN' and 'fewer to the right' in m for l, m in r))

    def test_words_inside_the_plot_warn(self):
        r = sc.check_chart(self.svg('<text x="300" y="200" font-size="13">1,000 sats</text><text x="48" y="150" font-size="13">×2</text>'))
        hit = [m for l, m in r if l == 'WARN' and 'stopped at' in m]
        self.assertTrue(hit and 'sats' in hit[0] and '×2' in hit[0])
        r = sc.check_chart(self.svg('<text x="300" y="200" font-size="13">how long the coins sat unspent</text>'))
        self.assertFalse(any('stopped at' in m for l, m in r))

    def test_held_out_multiplier_after_number_and_compact_transform(self):
        self.assertEqual(len(sc.PLOT_WORDS.findall('Held out (2026); 2× faster')), 2)
        self.assertEqual(sc.reversed_axes('<svg><g transform="translate(10-5)"><text x="1" y="2">3</text></g></svg>'), [])
        self.assertEqual(sc._placed_text('<svg><g transform="translate(10-5)"><text x="1" y="2">3</text></g></svg>')[0][:2], (11.0, -3.0))

    def test_drawn_title_is_empty_without_a_house_title(self):
        self.assertEqual(sc.drawn_title('<svg><text x="5" y="390" font-size="12">0</text><text x="16" y="30" font-size="24">Real title</text></svg>'), '')
        self.assertEqual(sc.drawn_title(self.svg('')), 'Bitcoin fees were 36% higher')

    def test_palette(self):
        self.assertEqual(sc.check_palette(self.svg('<rect x="1" y="1" width="9" height="9" fill="#c2571a"/><line stroke="#D0D7DE"/>')), [])
        r = sc.check_palette(self.svg('<rect x="1" y="1" width="9" height="9" fill="#ff00aa"/>'))
        self.assertTrue(r and r[0][0] == 'WARN' and '#ff00aa' in r[0][1])

    def test_one_title(self):
        page = '<figure class="fig" id="chart-a"><p class="ctitle">Bitcoin fees were 36% higher</p></figure><figure id="chart-b"><p class="ctitle">Fees soared</p></figure>'
        self.assertEqual(sc.check_one_title(self.svg(''), page, 'chart-a'), [])
        r = sc.check_one_title(self.svg(''), page, 'chart-b')
        self.assertTrue(r and r[0][0] == 'WARN' and 'Fees soared' in r[0][1])
        self.assertEqual(sc.check_one_title(self.svg(''), page, 'chart-missing'), [])
        self.assertEqual(sc.check_one_title(self.svg(''), page, None), [])

    def test_key_chart_form(self):
        bars = ''.join(f'<rect x="20" y="{100 + 40 * i}" width="{100 + 50 * i}" height="24" fill="#c2571a"/>' for i in range(4))
        self.assertEqual(sc.key_chart_form(self.svg(bars)), [])
        self.assertTrue(any('number in the title' in w for w in sc.key_chart_form(self.svg(bars, title='Bitcoin fees were higher'))))
        dots = ''.join(f'<circle cx="{i}" cy="{i}" r="3" fill="#c2571a"/>' for i in range(40))
        self.assertTrue(any('dots' in w for w in sc.key_chart_form(self.svg(dots))))
        lines = ''.join(f'<polyline points="0,{i} 9,9" fill="none" stroke="#2f6fb3"/>' for i in range(3))
        self.assertTrue(any('3 lines' in w for w in sc.key_chart_form(self.svg(lines))))
        one = '<polyline points="0,0 9,9" fill="none" stroke="#c2571a"/>' + dots[:200]
        self.assertEqual(sc.key_chart_form(self.svg(one)), [])
        self.assertTrue(any('multiplying' in w for w in sc.key_chart_form(self.svg(bars + '<text x="48" y="99" font-size="13">×2</text>'))))

    def test_columns_drawn_as_paths_are_bars(self):
        # rounded-top columns are filled closed paths (the December 28, 2026 release drew its key chart this way and was
        # told "no bars or line found"); an area under a line (L commands) is still not a bar
        col = lambda i: (f'<path d="M{60 + 90 * i}.0,300.0 V{104 + 20 * i}.0 Q{60 + 90 * i}.0,{100 + 20 * i}.0 {64 + 90 * i}.0,{100 + 20 * i}.0 '
                         f'H{116 + 90 * i}.0 Q{120 + 90 * i}.0,{100 + 20 * i}.0 {120 + 90 * i}.0,{104 + 20 * i}.0 V300.0 Z" fill="#2f6fb3" fill-opacity="0.85"/>')
        self.assertEqual(sc.key_chart_form(self.svg(''.join(col(i) for i in range(4)))), [])
        area = '<path d="M0,300 L100,200 L200,220 L300,300 Z" fill="#c2571a"/>'
        self.assertTrue(any('no bars or line' in w for w in sc.picture_form(self.svg(area))))
        # not bars: a legend swatch, a full-width panel, a marker drawn with arcs
        for d in ('M10,10 V22 Q10,24 12,24 H22 V10 Z', 'M0,0 V400 H600 V0 Z', 'M50,50 A5,5 0 1,0 60,50 A5,5 0 1,0 50,50 Z'):
            self.assertTrue(any('no bars or line' in w for w in sc.picture_form(self.svg(f'<path d="{d}" fill="#c2571a"/>'))), d)

    def test_picture_form_for_every_shared_chart(self):
        # picture_form is key_chart_form without the number-in-the-title rule; other shared charts may carry three lines
        bars = ''.join(f'<rect x="20" y="{100 + 40 * i}" width="{100 + 50 * i}" height="24" fill="#c2571a"/>' for i in range(4))
        self.assertEqual(sc.picture_form(self.svg(bars, title='Bitcoin fees were higher')), [])
        lines = lambda n: ''.join(f'<polyline points="0,{i} 9,9" fill="none" stroke="#2f6fb3"/>' for i in range(n))
        self.assertTrue(sc.picture_form(self.svg(lines(3))))
        self.assertEqual(sc.picture_form(self.svg(lines(3)), sc.OTHER_LINES_MAX), [])
        self.assertTrue(any('4 lines' in w for w in sc.picture_form(self.svg(lines(4)), sc.OTHER_LINES_MAX)))

    def test_picture_form_scatter_and_value_labels(self):
        dots = ''.join(f'<circle cx="{i}" cy="{i}" r="3" fill="#c2571a"/>' for i in range(200))
        trend = '<polyline points="0,0 9,9" fill="none" stroke="#c2571a"/>'
        self.assertTrue(any('scatter' in w for w in sc.picture_form(self.svg(dots + trend))))
        bars = ''.join(f'<rect x="20" y="{100 + 40 * i}" width="{100 + 50 * i}" height="24" fill="#c2571a"/>' for i in range(2))
        labels = '<text x="48" y="99" font-size="13">43.7×</text><text x="48" y="139" font-size="13">2020–22</text>'
        self.assertEqual(sc.picture_form(self.svg(bars + labels)), [])

    def test_size_class_title_needs_coins_not_people(self):
        self.assertTrue(sc.SIZE_CLASS.search('coins of 10,000+ BTC did over half the spending'))
        self.assertTrue(sc.SIZE_CLASS.search('Coins of 100 BTC or more'))
        self.assertFalse(sc.SIZE_CLASS.search('Bitcoin fees were 36% higher'))
        self.assertTrue(sc.NOT_PEOPLE.search('This counts coins, not people or purchases'))

    def test_new_stop_words(self):
        for w in ('from one fortnight to the next', 'what happened, and two what-ifs'):
            self.assertTrue(sc.PLOT_WORDS.search(w), w)
        self.assertFalse(sc.PLOT_WORDS.search('what happened next, if anything'))

    def test_new_chart_rules_only_warn_for_a_new_study(self):
        import json, tempfile
        d = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'outputs'))
        svg = self.svg('<rect x="1" y="1" width="9" height="30" fill="#ff00aa"/>' + self.ticks(['3', '2', '1']))
        open(os.path.join(d, 'outputs', 'm.svg'), 'w').write(svg)
        open(os.path.join(d, 'index.html'), 'w').write('<figure id="chart-m"><p class="ctitle">Another title</p></figure>')
        json.dump({'date': '2027-01-05', 'charts': [{'file': 'm.svg', 'figure': 'chart-m', 'caption': 'Bitcoin fees were higher in 2024.', 'alt': 'Bitcoin fee chart'}]},
                  open(os.path.join(d, 'study.json'), 'w'))
        r = sc.check_charts(d)
        for part in ('chart_palette', 'runs backwards', 'page titles this chart'):
            self.assertEqual([l for l, m in r if part in m], ['WARN'], part)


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
