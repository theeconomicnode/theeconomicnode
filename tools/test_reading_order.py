"""Release check "reading order": the article order fixed after the reader simulation (December 20, 2026)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_check as rc

GOOD = ('<main><div id="article"><section class="keys"><h2>The finding in one sentence</h2><p>F.</p></section>'
        '<section class="keys"><h2>In 30 seconds</h2><ul><li><b>A:</b> a.</li>'
        "<li><b>What it doesn't show:</b> who.</li></ul><p>Below: more.</p></section>"
        '<h2>What this means for you</h2><p>m</p><figure class="fig"><p>c</p></figure>'
        '<h2>The surprising part</h2><p>s</p><h2>The strongest counterargument</h2><p>c</p>'
        "<h2>How we measured, in short</h2><p>h</p><h2>What we can't tell</h2><p>l</p>"
        '<h2>Questions</h2></div>'
        '<details class="layer" id="evidence"><h3 id="how-we-measured">M</h3><h3 id="limits">L</h3></details></main>')


class ReadingOrder(unittest.TestCase):
    def test_tested_order_passes(self):
        self.assertEqual(rc.reading_order_errors(GOOD), [])

    def test_meaning_after_first_chart(self):
        bad = GOOD.replace('<h2>What this means for you</h2><p>m</p><figure class="fig"><p>c</p></figure>',
                           '<figure class="fig"><p>c</p></figure><h2>What this means for you</h2><p>m</p>')
        self.assertTrue(any('after the first chart' in e for e in rc.reading_order_errors(bad)))

    def test_last_point_and_below_line(self):
        bad = GOOD.replace("<b>What it doesn't show:</b>", '<b>Amounts, not people:</b>').replace('<p>Below: more.</p>', '')
        errs = ' '.join(rc.reading_order_errors(bad))
        self.assertIn("What it doesn", errs)
        self.assertIn('Below', errs)

    def test_too_long(self):
        bad = GOOD.replace('<p>s</p>', '<p>' + 'word ' * 1400 + '</p>')
        self.assertTrue(any('words of article text' in e for e in rc.reading_order_errors(bad)))

    def test_fixed_heading_may_carry_its_point(self):
        ok = GOOD.replace('<h2>The surprising part</h2>', '<h2>The surprising part: the yen and the pound are missing</h2>')
        self.assertEqual(rc.reading_order_errors(ok), [])
        ok = GOOD.replace('<h2>The surprising part</h2>', '<h2>The surprising part: the <em>yen</em> is missing</h2>')
        self.assertEqual(rc.reading_order_errors(ok), [])
        bad = GOOD.replace('<h2>The surprising part</h2>', '<h2>The surprising partner</h2>')
        self.assertTrue(any('The surprising part' in e for e in rc.reading_order_errors(bad)))

    def test_general_disclaimer_in_article_warns(self):
        self.assertEqual(rc.stock_disclaimer_warnings(GOOD), [])
        bad = GOOD.replace('<p>m</p>', "<p>It isn't a view on bitcoin as an investment.</p>")
        self.assertEqual(len(rc.stock_disclaimer_warnings(bad)), 1)
        for other in ('It says nothing about bitcoin as an investment.', 'This is not <b>financial advice</b>.'):
            self.assertEqual(len(rc.stock_disclaimer_warnings(GOOD.replace('<p>m</p>', f'<p>{other}</p>'))), 1)
        deep = GOOD.replace('<h3 id="limits">L</h3>', '<h3 id="limits">L</h3><p>This is not financial advice.</p>')
        self.assertEqual(rc.stock_disclaimer_warnings(deep), [])   # only the article is checked, not the closed layers

    def test_crowded_point_range_and_finding_words_warn(self):
        self.assertEqual(rc.number_load_warnings(GOOD, {'finding_sentence': 'From 2016 to 2024, fees were higher.'}), [])
        ok = GOOD.replace('<p>m</p>', '<p>In 2023–25, about 18 more of every 100 were spent than in 2013–16.</p>')
        self.assertEqual(rc.number_load_warnings(ok), [])           # years are not figures
        crowded = GOOD.replace('<b>A:</b> a.', '<b>A:</b> 10% slower, 36% higher, 21% to 46%, 9 for every 10, 100 with 136.')
        self.assertTrue(any('figures in one point' in w for w in rc.number_load_warnings(crowded)))
        ranged = GOOD.replace('<p>s</p>', '<p>About 79% higher (range 46% to 104%).</p>')
        self.assertTrue(any('range in the article' in w for w in rc.number_load_warnings(ranged)))
        deep = GOOD.replace('<h3 id="limits">L</h3>', '<h3 id="limits">L</h3><p>95% interval 21% to 46%, 8% to 24%, 46% to 104%.</p>')
        self.assertEqual(rc.number_load_warnings(deep), [])         # the closed layers keep their ranges
        chart = GOOD.replace('<figure class="fig"><p>c</p></figure>', '<figure class="fig"><p>1, 2, 3, 4, 5, 6 (range 1 to 2)</p></figure>')
        self.assertEqual(rc.number_load_warnings(chart), [])        # chart notes are checked elsewhere
        w = rc.number_load_warnings(GOOD, {'finding_sentence': 'Round in US dollars beyond chance, for the amount held.'})
        self.assertTrue(any('finding sentence' in x and 'beyond chance' in x for x in w))
        self.assertEqual(rc.number_load_warnings(GOOD, {'finding_sentence': 'Bitcoin that sat untouched for years moved again.'}), [])
        for unit in ('Fees rose in BTC terms.', 'Small coins of the same age moved more.', 'Amounts of 1,000 sats were rarer.'):
            self.assertTrue(rc.number_load_warnings(GOOD, {'finding_sentence': unit}), unit)
        for r in ('95% confidence interval 21 to 46', 'between 46% and 104%', 'range from 46% to 104%', '46%–104%', 'about 21% to 46% higher'):
            self.assertTrue(any('range in the article' in w for w in rc.number_load_warnings(GOOD.replace('<p>s</p>', f'<p>{r}</p>'))), r)
        faq = GOOD.replace('<h2>Questions</h2>', '<h2>Questions</h2><p>1, 2, 3, 4, 5, 6 (range 1% to 2%)</p>')
        self.assertEqual(rc.number_load_warnings(faq), [])          # answers under "Questions" are definitions
        example = GOOD.replace('<p>m</p>', '<p>Picture 100 amounts: 9 for every 10, and 36 went with 64 and 5.</p>')
        self.assertEqual(rc.number_load_warnings(example), [])      # the base of a worked example is not counted
        counts = GOOD.replace('<p>m</p>', '<p>In 2024, 2016 blocks, 2000 payments, 3, 4 and 5.</p>')
        self.assertTrue(any('5 figures' in w for w in rc.number_load_warnings(counts)))   # 2024 is a year; 2016 blocks is not


if __name__ == '__main__':
    unittest.main()
