"""Tests for tools/reading_paths.py: the chain-wording rule, booked and unpublished steps, and the page."""
import json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reading_paths as RP

THEMES = ['How Bitcoin functions as money']


def repo(paths, studies):
    d = tempfile.mkdtemp()
    json.dump({'paths': paths}, open(os.path.join(d, 'reading-paths.json'), 'w'))
    for slug, sj in studies.items():
        os.makedirs(os.path.join(d, 'studies', slug)); json.dump(sj, open(os.path.join(d, 'studies', slug, 'study.json'), 'w'))
    return d


def path(steps, intro='Why people ask this.'):
    return {'id': 'p', 'question': 'Is bitcoin money?', 'group': THEMES[0], 'intro': intro, 'steps': steps}


class ReadingPaths(unittest.TestCase):
    def setUp(self):
        self.sj = {'title': 'A study', 'date': '2026-12-10', 'finding_sentence': 'It found X.', 'does_not_show': 'Not Y.'}

    def tearDown(self):
        shutil.rmtree(getattr(self, 'd', ''), ignore_errors=True)

    def test_chain_words_refused_but_denials_pass(self):
        self.d = repo([path([{'study': 'a', 'why': 'It builds on the last one.'}])], {'a': self.sj})
        self.assertTrue(any('builds on' in e for e in RP.check(self.d, THEMES)))
        self.d = repo([path([{'study': 'a', 'why': 'A separate study, not a follow-up.'}])], {'a': self.sj})
        self.assertEqual(RP.check(self.d, THEMES), [])
        self.d = repo([path([{'study': 'a', 'why': 'Fees rose, so people waited.'}])], {'a': self.sj})
        self.assertTrue(RP.check(self.d, THEMES))

    def test_unknown_group_refused(self):
        p = path([{'study': 'a', 'why': 'It counts coins.'}]); p['group'] = 'Something else'
        self.d = repo([p], {'a': self.sj})
        self.assertTrue(any('research_themes' in e for e in RP.check(self.d, THEMES)))

    def test_unknown_study_slug_refused(self):
        self.d = repo([path([{'study': 'a', 'why': 'It counts coins.'}, {'study': 'typo', 'why': 'It asks about fees.'}])], {'a': self.sj})
        self.assertTrue(any("'typo' is not a study" in e for e in RP.check(self.d, THEMES)))
        os.makedirs(os.path.join(self.d, 'distribution'))
        open(os.path.join(self.d, 'distribution', 'releases.toml'), 'w').write('[[release]]\nslug = "typo"\n')
        self.assertEqual(RP.check(self.d, THEMES), [])

    def test_steps_published_booked_and_hidden(self):
        self.d = repo([path([{'study': 'a', 'why': 'It counts coins.'}, {'study': 'b', 'why': 'It asks about prices.'},
                             {'study': 'c', 'why': 'It asks about fees.'}])], {'a': self.sj})
        reg = {'studies': [{'slug': 'a', 'title': 'A study', 'published': True}]}
        booked = [{'slug': 'b', 'title': 'B study', 'date': '2026-12-24', 'question': 'Do prices move?'}]
        (p, st), = RP.visible(self.d, reg, booked)
        self.assertEqual([x['kind'] for x in st], ['study', 'coming'])
        page = RP.body({'research_themes': {'questions': THEMES}}, self.d, reg, booked)
        self.assertIn('It found X.', page); self.assertIn('Booked for December 24, 2026', page)
        self.assertIn('2 studies · 1 published so far', page); self.assertNotIn('c/', page)
        self.assertIn('not a chain of proven steps', page)

    def test_short_topic_names(self):
        self.d = repo([path([{'study': 'a', 'why': 'It counts coins.'}])], {'a': self.sj})
        reg = {'studies': [{'slug': 'a', 'title': 'A study', 'published': True}]}
        page = RP.body({'research_themes': {'questions': THEMES, 'short': {THEMES[0]: 'Money'}}}, self.d, reg, [])
        self.assertIn(f'data-g="0" data-id="money" title="{THEMES[0]}">Money <b>', page); self.assertIn(f'id="g0-h">{THEMES[0]}</h2>', page)
        self.assertEqual(RP.check_short({'questions': THEMES, 'short': {'_note': 'x', THEMES[0]: 'Money'}}), [])
        self.assertTrue(RP.check_short({'questions': THEMES, 'short': {'Other': 'Money'}}))
        self.assertTrue(RP.check_short({'questions': THEMES, 'short': {THEMES[0]: 'A name far too long for a phone chip'}}))

    def test_repeated_study_is_compact(self):
        p1 = path([{'study': 'a', 'why': 'It counts coins.'}])
        p2 = dict(path([{'study': 'a', 'why': 'It looks at fees.'}]), id='q', question='Are fees fair?')
        self.d = repo([p1, p2], {'a': self.sj})
        reg = {'studies': [{'slug': 'a', 'title': 'A study', 'published': True}]}
        page = RP.body({'research_themes': {'questions': THEMES}}, self.d, reg, [])
        self.assertEqual(page.count('It found X.'), 1); self.assertEqual(page.count('Not Y.'), 1)
        self.assertIn('It looks at fees.', page); self.assertIn('summarized under <a href="#p">Is bitcoin money?</a>', page)

    def test_path_without_published_study_is_left_out(self):
        self.d = repo([path([{'study': 'b', 'why': 'It asks about prices.'}])], {})
        self.assertEqual(RP.visible(self.d, {'studies': []}, [{'slug': 'b', 'title': 'B', 'date': '2026-12-24'}]), [])


if __name__ == '__main__':
    unittest.main()
