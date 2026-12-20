"""The 'In this layer' list and 'Back to the article' link build.py adds to a study's closed layers."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import build

PAGE = ('<div id="article"><p>Story</p></div>'
        '<details class="layer" id="evidence"><summary class="layer-h"><h2>Methods and full results</h2></summary>'
        '<h3 id="technical-summary">Technical summary</h3><p>a</p>'
        '<h3>The test, fixed before it was run</h3><details class="tbl-d"><summary>Show the numbers</summary></details>'
        '<h3>Full results</h3><p>c</p></details>'
        '<details class="layer" id="materials"><summary class="layer-h"><h2>Research materials</h2></summary>'
        '<h3>One</h3><h3>Two</h3></details>')


class LayerContents(unittest.TestCase):
    def test_list_links_every_heading(self):
        out = build.layer_contents(PAGE)
        self.assertEqual(out.count('class="layer-toc"'), 1)  # the short layer gets no list
        self.assertIn('href="#technical-summary"', out)
        self.assertIn('id="e-the-test-fixed-before-it-was-run"', out)
        self.assertIn('href="#e-the-test-fixed-before-it-was-run"', out)

    def test_back_link_sits_inside_the_layer(self):
        out = build.layer_contents(PAGE)
        ev = out[out.index('id="evidence"'):out.index('id="materials"')]
        self.assertIn('Back to the article', ev)
        self.assertLess(ev.index('Show the numbers'), ev.index('Back to the article'))

    def test_second_pass_changes_nothing(self):
        once = build.layer_contents(PAGE)
        self.assertEqual(build.layer_contents(once), once)


if __name__ == '__main__':
    unittest.main()
