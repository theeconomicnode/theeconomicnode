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


if __name__ == '__main__':
    unittest.main()
