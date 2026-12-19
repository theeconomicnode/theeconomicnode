"""Offline tests for the search-demand map. Run: python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import search_demand as sd  # noqa: E402

B = 'https://theeconomicnode.com'
ROOT = sd.ROOT


class DemandTests(unittest.TestCase):
    def setUp(self):
        mk = lambda t: {'title': t, 'url': B + '/x/', 'words': sd.words(t)}
        self.profiles = {'round': mk('Which currencies do Bitcoin amounts round to? Dollars, euros, yen'),
                         'fees': mk('When bitcoin blocks come slower, fees rise. Miners and block times'),
                         'live': mk('A real study')}
        self.real = sd.load_profiles()

    def rows(self):
        return [('do bitcoin amounts round to dollars', B + '/research/which-currencies-do-bitcoin-amounts-round-to/', 3, 60, 6.0),
                ('do miners manipulate difficulty adjustment timestamps', B + '/research/x/', 1, 40, 9.0),
                ('bitcoin fees', B + '/', 0, 50, 30.0),
                ('lightning channel liquidity cost', B + '/', 0, 30, 25.0),
                ('rare', B + '/', 0, 2, 4.0)]

    def test_map(self):
        c = sd.classify(self.rows(), self.profiles)
        self.assertEqual(c['do bitcoin amounts round to dollars']['kind'], 'mapped')
        self.assertEqual(c['do bitcoin amounts round to dollars']['study'], 'round')
        self.assertEqual(sd.classify([('why bitcoin fees are rising', B + '/', 0, 40, 9.0)], self.profiles)['why bitcoin fees are rising']['kind'], 'mapped')
        self.assertNotIn('economic node bitcoin', sd.classify([('economic node bitcoin', B + '/', 5, 40, 1.0)], self.profiles))   # brand
        self.assertNotEqual(sd.classify([('bitcoin prices studies', B + '/', 0, 40, 9.0)], self.profiles)['bitcoin prices studies']['kind'], 'mapped')
        self.assertEqual(c['lightning channel liquidity cost']['kind'], 'none')
        self.assertNotIn('rare', c)                                     # under the minimum
        self.assertNotEqual(c['bitcoin fees']['kind'], 'mapped')        # one generic word never maps

    def test_weak_results(self):
        weak = [{'title': 'What is the Lightning Network?', 'url': 'https://www.coinbase.com/learn/x', 'snippet': 'An introduction'},
                {'title': 'Lightning explained', 'url': 'https://medium.com/a', 'snippet': 'My view'}]
        strong = [{'title': 'Working paper on channel liquidity', 'url': 'https://www.bis.org/p', 'snippet': 'We find'},
                  {'title': 'Dataset', 'url': 'https://example.org/d', 'snippet': 'regression on a dataset of channels'}]
        self.assertEqual(sd.assess(weak)[0], 'incomplete')                   # two results read: never 'weak'
        self.assertEqual(sd.assess(weak * 3)[0], 'weak')
        self.assertEqual(sd.assess(strong * 3)[0], 'covered')
        self.assertTrue(sd.empirical({'title': 'x', 'url': 'https://www.bis.org/p', 'snippet': ''}))
        self.assertFalse(sd.empirical({'title': 'x', 'url': 'https://arabis.org/p', 'snippet': ''}))

    def test_section_marks_state(self):
        text, R = sd.section(self.rows(), self.profiles, {'lightning channel liquidity cost': {'checked': '2027-01-05', 'results': [
            {'title': 'Intro', 'url': 'https://www.kraken.com/x', 'snippet': ''}] * 5}})
        self.assertIn('Too early to read', text)                        # 182 impressions
        self.assertIn('weak results (0 of 5', text)
        self.assertIn('Searches mapped to studies', text)

    def test_run_section_saves_month(self):
        with tempfile.TemporaryDirectory() as d:
            sd.run_section(self.rows(), root=ROOT, state=d, month='2027-01')
            self.assertTrue(os.path.isfile(os.path.join(d, 'monitor', 'search-demand', '2027-01.json')))
            os.makedirs(os.path.join(d, 'monitor', 'search-demand'), exist_ok=True)
            with open(os.path.join(d, 'monitor', 'search-demand', 'serp-checks.json'), 'w') as f:
                f.write('{broken,')
            sd.run_section(self.rows(), state=d, month='2027-01')               # a broken hand edit does not lose the map


if __name__ == '__main__':
    unittest.main()
