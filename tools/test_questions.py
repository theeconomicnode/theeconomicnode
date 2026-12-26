import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import questions as Q

REG = {'studies': [{'slug': 'a-study', 'title': 'A study', 'published': True}, {'slug': 'b-study', 'title': 'B', 'published': False}]}
S = {'base_url': 'https://example.org', 'name': 'TEN'}


def make(entries, nay=None):
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, 'studies', 'a-study'))
    json.dump({'short_answer': 'It did.', 'does_not_show': 'Why.', 'version': '1.0', 'date': '2026-12-01'}, open(os.path.join(d, 'studies', 'a-study', 'study.json'), 'w'))
    json.dump({'statuses': {}, 'studies': entries, 'not_answered_yet': nay or []}, open(os.path.join(d, 'questions.json'), 'w'))
    return d


GOOD = {'a-study': {'id': 'q-a-thing', 'ask': 'Did Bitcoin do a thing?', 'status': 'answered', 'card': 'It did.', 'found': 'It did.', 'not_established': 'Why.', 'interpret': 'Read with care.'}}


class T(unittest.TestCase):
    def test_good(self):
        self.assertEqual(Q.errors(make(GOOD), REG), [])

    def test_description_field(self):
        card = 'x' * 200
        self.assertEqual(Q.meta_description(card, description='One whole sentence of the right length that is written by hand for search, and it ends well.'),
                         'One whole sentence of the right length that is written by hand for search, and it ends well.')
        self.assertEqual(Q.meta_description('It did.'), 'It did.')
        ok = dict(GOOD['a-study'], description='One whole sentence of the right length that is written by hand for search, and it ends well.')
        self.assertEqual(Q.errors(make({'a-study': ok}), REG), [])
        for bad in ('Too short.', 'No full stop at the end of this hand written description that is long enough to pass', 'x. ' * 60):
            e = dict(GOOD['a-study'], description=bad)
            self.assertTrue(any('"description"' in m for m in Q.errors(make({'a-study': e}), REG)), bad)

    def test_missing_entry(self):
        d = make({})
        self.assertEqual(Q.errors(d, REG), [])
        self.assertEqual(Q.missing(d, REG), ['a-study'])

    def test_bad_status_and_unpublished(self):
        e = dict(GOOD); e['a-study'] = dict(GOOD['a-study'], status='proved')
        e['b-study'] = {'id': 'q-b', 'ask': 'Bitcoin?', 'status': 'answered'}
        bad = Q.errors(make(e), REG)
        self.assertTrue(any('status must be' in x for x in bad))
        self.assertTrue(any('not a published study' in x for x in bad))

    def test_payload_copies_answer_and_hides_private_open(self):
        nay = [{'id': 'n-x', 'ask': 'Why?', 'state': 'planned', 'public': False}, {'id': 'n-y', 'ask': 'How?', 'state': 'planned', 'public': True}]
        p = Q.payload(make(GOOD, nay), S, REG)
        self.assertEqual(p['questions'][0]['shortAnswer'], 'It did.')
        self.assertEqual([n['id'] for n in p['notAnsweredYet']], ['n-y'])

    def test_number_must_be_in_study(self):
        e = {'a-study': dict(GOOD['a-study'], found='It did 7 times.')}
        self.assertTrue(any('number 7' in x for x in Q.errors(make(e), REG)))
        e = {'a-study': dict(GOOD['a-study'], found='It did 7 times.', number_notes={'7': 'restated'})}
        self.assertEqual(Q.errors(make(e), REG), [])

    def test_too_long_interpretation(self):
        e = {'a-study': dict(GOOD['a-study'], interpret=' '.join(['word'] * 60))}
        self.assertTrue(any('limit 45' in x for x in Q.errors(make(e), REG)))

    def test_pages_off_by_default(self):
        d = make(GOOD)
        self.assertEqual(Q.pages(S, d, REG), [])

    def test_real_file_is_valid(self):
        reg = json.load(open(os.path.join(Q.ROOT, 'studies.json'), encoding='utf-8'))
        self.assertEqual(Q.errors(Q.ROOT, reg), [])


if __name__ == '__main__':
    unittest.main()


class AutoEntryTest(unittest.TestCase):
    def test_new_study_gets_an_entry_without_questions_json(self):
        import questions as Q
        slug = 'bitcoin-do-small-coins-pay-more-than-their-share-of-fees'
        e = Q.auto_entry(Q.ROOT, slug)
        self.assertTrue(e and e['auto'] and e['ask'].endswith('?'))
        self.assertEqual(e['status'], 'partly')
        self.assertEqual(Q._editorial(Q.ROOT, slug, e), [])
        reg = {'studies': [{'slug': slug, 'published': True}]}
        self.assertIn(slug, Q.entries(Q.ROOT, reg))
        self.assertEqual(Q.missing(Q.ROOT, reg), [])
