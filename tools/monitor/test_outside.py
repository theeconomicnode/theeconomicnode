"""Offline tests for the outside-use register section and the three loops of the monthly impact report."""
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import impact as I


class Outside(unittest.TestCase):
    def test_candidates_skip_registered_work(self):
        with tempfile.TemporaryDirectory() as d:
            json.dump({'entries': [{'study': 'a', 'kind': 'data_use', 'evidence': 'reuse', 'status': 'verified',
                                    'work': {'title': 'Known', 'url': 'https://doi.org/10.1/known'}}]}, open(os.path.join(d, 'external.json'), 'w'))
            R = {'citations': [('a', 'Known', 2027, 'https://doi.org/10.1/known'), ('a', 'New paper', 2027, 'https://doi.org/10.1/new')],
                 'classified': [], 'credited': ['someone/repo'], 'stats': [('a', 10, 7)]}
            text = '\n'.join(I.outside_use(d, R))
            self.assertIn('New paper', text)
            self.assertIn('someone/repo', text)
            self.assertNotIn('Known https', text)
            self.assertIn('traffic, not use): 7', text)

    def test_loops_count_shared_measures(self):
        pub = [{'slug': 'a'}, {'slug': 'b'}]
        sjs = {'a': {'measures': ['m1', 'm2'], 'open_questions': [{'id': 'q', 'origin': {'type': 'unexpected_finding'}}]},
               'b': {'measures': ['m1'], 'depends_on': [{'kind': 'finding', 'id': 'F1', 'study': 'a'}]}}
        text = '\n'.join(I.loops(tempfile.gettempdir(), pub, sjs, {}))
        self.assertIn('two or more published studies: 1 of 2', text)
        self.assertIn('finding: 1', text)
        self.assertIn('unexpected_finding 1', text)


if __name__ == '__main__':
    unittest.main()
