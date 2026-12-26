"""Tests for tools/glossary.py: registry links, published-only entries, missing measures and the page."""
import json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glossary as G

S = {'name': 'The Economic Node', 'base_url': 'https://theeconomicnode.com'}


def repo(entries, measures, studies=('a',)):
    d = tempfile.mkdtemp()
    json.dump({'topics': [{'id': 'spending', 'label': 'Spending'}], 'entries': entries}, open(os.path.join(d, 'glossary.json'), 'w'))
    json.dump({'measures': measures}, open(os.path.join(d, 'measures.json'), 'w'))
    for slug in studies:
        os.makedirs(os.path.join(d, 'studies', slug)); json.dump({}, open(os.path.join(d, 'studies', slug, 'study.json'), 'w'))
    return d


M = [{'id': 'turnover', 'introduced_by': 'a', 'versions': [{'version': '1', 'date': '2026-12-11'}]},
     {'id': 'fees', 'introduced_by': 'z', 'versions': [{'version': '1', 'date': '2026-12-10'}]}]
E = [{'id': 'value-turnover', 'term': 'Value turnover', 'topic': 'spending', 'plain': 'How often.', 'how': 'Spent / held.', 'measure': 'turnover', 'registry_version': '1'},
     {'id': 'fee-burden', 'term': 'Fee burden', 'topic': 'spending', 'plain': 'Fee share.', 'how': 'Fee / value.', 'measure': 'fees', 'registry_version': '1'},
     {'id': 'sat', 'term': 'Sat', 'topic': 'spending', 'plain': 'A small unit.', 'how': 'One hundred millionth.', 'first_used': 'a'}]
REG = [{'slug': 'a', 'title': 'Study A', 'published': True, 'date': '2026-12-11'}]


class Glossary(unittest.TestCase):
    def setUp(self): self.d = repo(E, M)
    def tearDown(self): shutil.rmtree(self.d, ignore_errors=True)

    def test_check_passes_and_refuses_bad_links(self):
        self.assertEqual(G.check(self.d), [])
        shutil.rmtree(self.d); self.d = repo(E + [{'id': 'x', 'term': 'X', 'topic': 'spending', 'plain': 'p', 'how': 'h', 'measure': 'nope'}], M)
        self.assertTrue(any('not in measures.json' in e for e in G.check(self.d)))

    def test_new_registry_version_needs_entry_review(self):
        m = json.loads(json.dumps(M)); m[0]['versions'].append({'version': '2', 'date': '2026-12-20'})
        shutil.rmtree(self.d); self.d = repo(E, m)
        self.assertTrue(any('registry is at version 2' in e for e in G.check(self.d)))

    def test_only_published_measures_show(self):
        ids = [x['id'] for x in G.entries(self.d, REG)]
        self.assertEqual(ids, ['sat', 'value-turnover'])
        page = G.body(S, self.d, REG)
        self.assertIn('version 1</a>, December 11, 2026', page); self.assertNotIn('Fee burden', page)
        self.assertIn('In TEN operational definitions. https://theeconomicnode.com/glossary/#sat', page)

    def test_missing_lists_published_measures_without_entry(self):
        shutil.rmtree(self.d); self.d = repo(E[2:], M)
        self.assertEqual(G.missing(self.d, REG), ['turnover'])


if __name__ == '__main__':
    unittest.main()


class AutoGlossaryTest(unittest.TestCase):
    def test_measure_without_entry_shows_automatically(self):
        import glossary as G
        reg = json.load(open(os.path.join(G.ROOT, 'studies.json'), encoding='utf-8'))['studies']
        data = G.load()
        keep = [x for x in data['entries'] if x.get('measure') != 'six-confirmation-bunching']
        orig = G.load
        try:
            G.load = lambda root=G.ROOT: {**data, 'entries': keep}
            shown = {x['id']: x for x in G.entries(G.ROOT, reg)}
        finally:
            G.load = orig
        self.assertTrue(shown['six-confirmation-bunching'].get('auto'))
        # a measure with no hand-written entry never holds a release: each one is shown automatically (founder, Dec 24, 2026)
        self.assertTrue(all(shown[m].get('auto') for m in G.missing(G.ROOT, reg)))
