import json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import research_index as RI

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


class Fixture(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, 'studies', 's1'))
        json.dump({'studies': [{'slug': 's1', 'title': 'Study one', 'published': True}]}, open(os.path.join(self.d, 'studies.json'), 'w'))
        self.sj = {'prior_work': [{'citation': 'A (2020), Paper', 'status': 'read', 'how': 'full text', 'url': 'https://example.org/a'}],
                   'literature_search': {'not_included': [{'citation': 'B (2019), Other', 'reason': 'full text unavailable'}]}}
        self.ix = {'topics': {'fees': 'Fees'}, 'exclude': [],
                   'sources': [{'id': 'a', 'authors': ['Ann A'], 'title': 'Paper', 'year': 2020, 'url': 'https://example.org/a/', 'topics': ['fees'],
                                'note': {'finding': 'f', 'method': 'm', 'data': 'd', 'evidence': 'e'}},
                               ],
                   'not_included': [{'id': 'b', 'authors': ['Bob B'], 'title': 'Other', 'year': 2019, 'url': 'https://example.org/b',
                                     'aliases': ['B (2019), Other'], 'topics': ['fees'], 'reason': 'Full text behind a paywall.'}],
                   'datasets': []}
        self.write()

    def write(self):
        json.dump(self.sj, open(os.path.join(self.d, 'studies', 's1', 'study.json'), 'w'))
        json.dump(self.ix, open(os.path.join(self.d, 'research-index.json'), 'w'))

    def tearDown(self): shutil.rmtree(self.d)

    def test_ok_and_read_by_url(self):
        self.assertEqual(RI.errors(self.d), [])
        es = {e['id']: e for e in RI.merged(self.d)[0]}
        self.assertTrue(RI.assessed(es['a'])); self.assertNotIn('b', es)
        self.assertEqual([x['id'] for x in RI.not_included(self.d)], ['b'])

    def test_listed_only_entry_fails(self):
        self.ix['sources'].append({'id': 'c', 'authors': ['Cy C'], 'title': 'T', 'year': 2024, 'url': 'https://example.org/c', 'topics': ['fees']})
        self.write()
        self.assertTrue(any('not read in full and assessed' in x for x in RI.errors(self.d)))

    def test_not_included_needs_reason_and_no_note(self):
        del self.ix['not_included'][0]['reason']; self.ix['not_included'][0]['note'] = {'finding': 'x'}; self.write()
        errs = RI.errors(self.d)
        self.assertTrue(any('missing reason' in x for x in errs)); self.assertTrue(any('has a note' in x for x in errs))

    def test_unmatched_prior_work_fails(self):
        self.sj['prior_work'].append({'citation': 'C (2021)', 'status': 'read', 'how': 'full text'}); self.write()
        self.assertTrue(any('C (2021)' in x for x in RI.errors(self.d)))

    def test_note_without_full_reading_fails(self):
        self.sj['prior_work'][0]['how'] = 'abstract only'; self.write()
        self.assertTrue(any('no record of a full reading' in x for x in RI.errors(self.d)))

    def test_strict_credit(self):
        del self.ix['sources'][0]['authors']; self.write()
        self.assertTrue(any('missing authors' in x for x in RI.errors(self.d)))

    def test_verdict_words_refused(self):
        self.ix['sources'][0]['note']['evidence'] = 'This debunks the claim.'; self.write()
        self.assertTrue(any('verdict' in x for x in RI.errors(self.d)))

    def test_checks_rows_wait_in_queue_not_on_page(self):
        json.dump({'sources': [{'id': 'c', 'authors': ['Cy C'], 'title': 'T', 'year': 2024, 'url': 'https://example.org/c',
                                'topics': ['fees'], 'note': {'finding': 'x'}}]}, open(os.path.join(self.d, 'research-index-checks.json'), 'w'))
        self.assertNotIn('c', {e['id'] for e in RI.merged(self.d)[0]})
        self.assertEqual([x['id'] for x in RI.queue(self.d)], ['c'])
        S = {'base_url': 'https://x', 'name': 'TEN'}
        self.assertNotIn('example.org/c', RI.body(S, self.d)); self.assertIn('Not included', RI.body(S, self.d))


class Responses(Fixture):
    def test_relation_shown_and_checked(self):
        self.sj['prior_work'][0].update(relation='extends', comparison='We add 2021-2026.'); self.write()
        self.assertEqual(RI.errors(self.d), [])
        S = {'base_url': 'https://x', 'name': 'TEN'}
        self.assertIn('We extend it', RI.body(S, self.d))
        r = [x for x in RI.json_index(S, self.d)['sources'] if x['id'] == 'a'][0]
        self.assertEqual(r['our_responses'][0]['relation'], 'extends')
        self.sj['prior_work'][0]['relation'] = 'debunks'; self.write()
        self.assertTrue(any('relation' in x for x in RI.errors(self.d)))


class Live(unittest.TestCase):
    def test_repository_index_passes(self):
        self.assertEqual(RI.errors(ROOT), [])


if __name__ == '__main__':
    unittest.main()
