"""Offline tests for the search-demand map. Run: python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import search_demand as sd  # noqa: E402

B = 'https://theeconomicnode.com'


class DemandTests(unittest.TestCase):
    def setUp(self):
        self.profiles = sd.load_profiles()

    def rows(self):
        return [('do bitcoin amounts round to dollars', B + '/research/which-currencies-do-bitcoin-amounts-round-to/', 3, 60, 6.0),
                ('do miners manipulate difficulty adjustment timestamps', B + '/research/x/', 1, 40, 9.0),
                ('bitcoin fees', B + '/', 0, 50, 30.0),
                ('lightning channel liquidity cost', B + '/', 0, 30, 25.0),
                ('rare', B + '/', 0, 2, 4.0)]

    def test_map(self):
        c = sd.classify(self.rows(), self.profiles)
        self.assertEqual(c['do bitcoin amounts round to dollars']['kind'], 'mapped')
        self.assertIn(c['do bitcoin amounts round to dollars']['study'], ('which-currencies-do-bitcoin-amounts-round-to', 'does-anyone-price-in-bitcoin'))
        self.assertEqual(c['lightning channel liquidity cost']['kind'], 'none')
        self.assertNotIn('rare', c)                                     # under the minimum
        self.assertNotEqual(c['bitcoin fees']['kind'], 'mapped')        # one generic word never maps

    def test_weak_results(self):
        weak = [{'title': 'What is the Lightning Network?', 'url': 'https://www.coinbase.com/learn/x', 'snippet': 'An introduction'},
                {'title': 'Lightning explained', 'url': 'https://medium.com/a', 'snippet': 'My view'}]
        strong = [{'title': 'Working paper on channel liquidity', 'url': 'https://www.bis.org/p', 'snippet': 'We find'},
                  {'title': 'Dataset', 'url': 'https://example.org/d', 'snippet': 'regression on a dataset of channels'}]
        self.assertEqual(sd.assess(weak)[0], 'weak')
        self.assertEqual(sd.assess(strong)[0], 'covered')

    def test_section_marks_state(self):
        text, R = sd.section(self.rows(), self.profiles, {'lightning channel liquidity cost': {'checked': '2027-01-05', 'results': [
            {'title': 'Intro', 'url': 'https://www.kraken.com/x', 'snippet': ''}]}})
        self.assertIn('Too early to read', text)                        # 182 impressions
        self.assertIn('weak results (0 of 1', text)
        self.assertIn('Searches mapped to studies', text)

    def test_run_section_saves_month(self):
        with tempfile.TemporaryDirectory() as d:
            sd.run_section(self.rows(), state=d, month='2027-01')
            self.assertTrue(os.path.isfile(os.path.join(d, 'monitor', 'search-demand', '2027-01.json')))
            json.load(open(os.path.join(d, 'monitor', 'search-demand', '2027-01.json')))


if __name__ == '__main__':
    unittest.main()
