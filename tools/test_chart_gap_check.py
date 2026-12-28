import unittest, chart_gap_check as g

BAND = '<rect class="gap-band" x="10" y="0" width="40" height="90" fill="#d0d7de" opacity="0.4"/>'
LAB = '<text class="gap-label" x="12" y="14">held out of testing</text>'


class T(unittest.TestCase):
    def test_declared_and_drawn(self):
        self.assertEqual(g.check_chart(f'<svg>{BAND}{LAB}</svg>', [{'label': 'held out of testing'}]), [])

    def test_declared_no_band(self):
        r = g.check_chart(f'<svg>{LAB}</svg>', [{'label': 'held out of testing'}])
        self.assertEqual([x[0] for x in r], ['FAIL'])

    def test_declared_no_label(self):
        r = g.check_chart(f'<svg>{BAND}</svg>', [{'label': 'held out of testing'}])
        self.assertEqual([x[0] for x in r], ['FAIL'])

    def test_jargon_label(self):
        r = g.check_chart(f'<svg>{BAND}<text class="gap-label">holdout</text></svg>', [{'label': 'holdout'}])
        self.assertTrue(any('jargon' in m for _, m in r))

    def test_undeclared_gap_words_warn(self):
        r = g.check_chart('<svg><text>2026 held out</text></svg>', None)
        self.assertEqual([x[0] for x in r], ['WARN'])

    def test_plain_chart_clean(self):
        self.assertEqual(g.check_chart('<svg><text>Spent per year</text></svg>', None), [])


if __name__ == '__main__':
    unittest.main()
