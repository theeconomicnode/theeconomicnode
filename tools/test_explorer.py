"""Tests for tools/explorer.py: which links the research explorer may draw, and when the page is built."""
import json, os, shutil, sys, tempfile, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explorer as X

S = {'research_themes': {'questions': ['How Bitcoin functions as money']}, 'research_relations': {'provides_context': 'Provides context'}}


def repo(studies, assigned=None):
    d = tempfile.mkdtemp()
    json.dump({'themes': [{'name': 'Velocity of money', 'question': 'How Bitcoin functions as money', 'about': ''}],
               'studies': {s: 'Velocity of money' for s in studies} if assigned is None else assigned},
              open(os.path.join(d, 'explorer-themes.json'), 'w'))
    for slug, th in studies.items():
        os.makedirs(os.path.join(d, 'studies', slug))
        json.dump({'title': slug.upper(), 'themes': th, 'finding_sentence': 'It found X.', 'date': '2026-12-1' + slug[-1]},
                  open(os.path.join(d, 'studies', slug, 'study.json'), 'w'))
    return d


TH = {'question': 'How Bitcoin functions as money', 'mechanism': ['velocity of money']}
NODES = [{'id': 'a1', 'title': 'A', 'url': '/research/a1/'}, {'id': 'b2', 'title': 'B', 'url': '/research/b2/'}]


class Explorer(unittest.TestCase):
    def setUp(self): self.d = repo({'a1': TH, 'b2': TH})
    def tearDown(self): shutil.rmtree(self.d, ignore_errors=True)

    def test_reaching_the_count_launches_nothing_without_the_founders_go(self):
        os.environ.pop('TEN_EXPLORER_PREVIEW', None)
        with mock.patch.object(X, 'LAUNCH_APPROVED', False):
            self.assertFalse(X.live(20)); self.assertFalse(X.live(500)); self.assertEqual(X.card(self.d, S, {'nodes': NODES, 'edges': []}, X.LAUNCH_AT), '')

    def test_only_stated_and_untested_links_between_published_studies(self):
        edges = [{'source': 'a1', 'target': 'b2', 'type': 'provides_context', 'status': 'substantiated', 'explanation': 'Same bands.'},
                 {'source': 'a1', 'target': 'b2', 'type': 'possible_connection', 'status': 'untested', 'explanation': 'Is it the same change?'},
                 {'source': 'a1', 'target': '8', 'type': 'provides_context', 'status': 'pending', 'explanation': 'Not out yet.'},
                 {'source': 'a1', 'target': 'b2', 'type': 'part_of_theme', 'status': 'substantiated', 'explanation': 'Same topic.'},
                 {'source': 'b2', 'target': 'a1', 'type': 'provides_context', 'status': 'substantiated', 'explanation': ''}]
        d = X.data(self.d, S, {'nodes': NODES, 'edges': edges})
        self.assertEqual([(l['kind'], l['label']) for l in d['links']], [('stated', 'Provides context'), ('open', 'Possible connection')])
        errs = X.check(self.d, S, {'nodes': NODES, 'edges': edges})
        self.assertTrue(any('part_of_theme' in e for e in errs)); self.assertTrue(any('no explanation' in e for e in errs))

    def test_study_without_theme_is_refused(self):
        shutil.rmtree(self.d); self.d = repo({'a1': TH, 'b2': {'question': 'Something else', 'mechanism': []}})
        errs = X.check(self.d, S, {'nodes': NODES, 'edges': []})
        self.assertEqual(len(errs), 2)
        edges = [{'source': 'a1', 'target': 'b2', 'type': 'provides_context', 'status': 'substantiated', 'explanation': 'Same bands.'}]
        self.assertEqual(X.data(self.d, S, {'nodes': NODES, 'edges': edges})['links'], [])  # b2 is not on the map

    def test_map_label_replaces_the_name_and_keeps_the_page_title(self):
        def label(m):
            p = os.path.join(self.d, 'explorer-themes.json')
            with open(p) as f: r = json.load(f)
            with open(p, 'w') as f: json.dump(dict(r, map_labels=m), f)
            return X.check(self.d, S, {'nodes': NODES, 'edges': []})
        self.assertEqual(label({'a1': 'Is it so?'}), [])
        d = X.data(self.d, S, {'nodes': NODES, 'edges': []})
        self.assertEqual([(s['title'], s['page_title']) for s in d['studies']], [('Is it so?', 'A1'), ('B2', 'B2')])
        self.assertEqual(len(label({'a1': 'A statement', 'c3': 'Not out yet?'})), 2)

    def test_theme_registry_is_enforced(self):
        shutil.rmtree(self.d); self.d = repo({'a1': TH, 'b2': TH}, {'a1': 'Velocity of money', 'c3': 'Made-up theme'})
        errs = X.check(self.d, S, {'nodes': NODES, 'edges': []})
        self.assertTrue(any('b2 has no theme in explorer-themes.json' in e for e in errs))
        self.assertTrue(any("c3 is given the theme 'Made-up theme'" in e for e in errs))
        d = X.data(self.d, S, {'nodes': NODES, 'edges': []})
        self.assertEqual([(s['id'], s['idea']) for s in d['studies']], [('a1', 'Velocity of money')])

    @mock.patch.object(X, 'LAUNCH_APPROVED', True)
    def test_shared_card_follows_the_launch_gate(self):
        os.environ.pop('TEN_EXPLORER_PREVIEW', None)
        self.assertEqual(X.card(self.d, S, {'nodes': NODES, 'edges': []}, X.LAUNCH_AT - 1), '')
        c = X.card(self.d, S, {'nodes': NODES, 'edges': []}, X.LAUNCH_AT)
        self.assertIn('Our Bitcoin research map', c); self.assertIn('href="/research/explore/"', c)
        os.environ['TEN_EXPLORER_PREVIEW'] = '1'
        try: self.assertEqual(X.card(self.d, S, {'nodes': NODES, 'edges': []}, 3), c)
        finally: os.environ.pop('TEN_EXPLORER_PREVIEW')

    @mock.patch.object(X, 'LAUNCH_APPROVED', True)
    def test_home_card_draws_every_study_and_each_linked_pair_once(self):
        os.environ.pop('TEN_EXPLORER_PREVIEW', None)
        edges = [{'source': 'a1', 'target': 'b2', 'type': 'possible_connection', 'status': 'untested', 'explanation': 'Is it the same change?'},
                 {'source': 'a1', 'target': 'b2', 'type': 'provides_context', 'status': 'substantiated', 'explanation': 'Same bands.'}]
        g = {'nodes': NODES, 'edges': edges}
        self.assertEqual(X.home_card(self.d, S, g, X.LAUNCH_AT - 1), '')
        c = X.home_card(self.d, S, g, X.LAUNCH_AT)
        self.assertEqual((c.count('<circle'), c.count('<path'), c.count('class="o"')), (2, 1, 0))
        self.assertIn('href="/research/explore/"', c)

    @mock.patch.object(X, 'LAUNCH_APPROVED', True)
    def test_page_waits_for_the_launch_count(self):
        os.environ.pop('TEN_EXPLORER_PREVIEW', None)
        self.assertFalse(X.live(5)); self.assertTrue(X.live(X.LAUNCH_AT))
        os.environ['TEN_EXPLORER_PREVIEW'] = '1'
        try: self.assertTrue(X.live(5))
        finally: os.environ.pop('TEN_EXPLORER_PREVIEW')
        page = X.body(self.d, S, {'nodes': NODES, 'edges': []})
        self.assertIn('One study explains the link', page); self.assertNotIn('Tested link', page)
        self.assertIn('<a href="/research/a1/">A1</a>', page)

    def test_translated_map_rebuilds_its_changing_parts_and_shows_new_strings_in_english(self):
        g = {'nodes': NODES, 'edges': [{'source': 'a1', 'target': 'b2', 'type': 'provides_context', 'status': 'substantiated', 'explanation': 'Same <bands>.'}]}
        page = '<main id="main">' + X.body(self.d, S, g) + '</main>'
        d, src = X.page_data(page), X.source(page)
        self.assertNotIn('<script>', src); self.assertIn('<p>Same &lt;bands&gt;.</p>', src); self.assertIn('<p>{n} studies</p>', src)
        self.assertEqual(len(X.words(d)), len(set(X.words(d))))
        tr = {'A1': 'Uno', 'It found X.': 'Halló X.', '{n} studies': '{n} estudios', 'Find a study': 'Buscar un estudio'}   # B2 is new: no translation yet
        out = X.fill(src, d, tr, {'/research/a1/': ('Uno', '')}, lambda p: '/es' + p, {'stop': '. ', 'en': '(en inglés)'})
        got = X.page_data(out)
        self.assertEqual([(s['title'], s['page_title'], s['url'], s.get('en')) for s in got['studies']],
                         [('Uno', 'Uno', '/es/research/a1/', None), ('B2', 'B2', '/research/b2/', True)])
        self.assertEqual((got['t']['many'], got['t']['en'], got['studies'][0]['finding']), ('{n} estudios', '(en inglés)', 'Halló X.'))
        self.assertIn('placeholder="Buscar un estudio"', out)
        self.assertNotIn('data-map', out); self.assertIn('<a href="/es/research/a1/">Uno</a>', out)

    def test_study_pages_get_every_rule_the_card_needs(self):
        css = X.card_css(X.ROOT)   # they do not load style.css: without these the picture is a black shape
        for rule in ('--c0:', '.mapcard svg{', '.mapcard path{fill:none', '.mapcard .me{fill:none', 'border:1px solid', '@media (max-width:600px)'):
            self.assertIn(rule, css)
        self.assertEqual(css.count('{'), css.count('}')); self.assertNotIn('</', css)

    @mock.patch.object(X, 'LAUNCH_APPROVED', True)
    def test_translated_pages_get_their_own_card_and_next_line_only_while_the_map_is_live(self):
        s = dict(S, where_next={'entries': [{'lead': 'See how.', 'text': 'Open it.', 'href': X.PATH}]})
        d = X.data(self.d, s, {'nodes': NODES, 'edges': []})
        page = X.CARD_MARK + '<ul></ul>' + '<!--map:next:a1-->'
        self.assertEqual(X.localize(page, d, None), '<ul></ul>')
        out = X.localize(page, d, {X.CARD_TITLE: 'Mapa', 'See how.': 'Vea.'})
        self.assertIn('Mapa</h2>', out); self.assertIn('<h3>Vea.</h3><p>Open it. The dot with a ring around it is this study.</p>', out)
        self.assertEqual(out.count('class="me"'), 1)   # only the study page's card rings a study
        home = X.localize_home('<main><section class="tr-group" data-group="research">x</section><h2>y</h2></main>', d, {X.CARD_TITLE: 'Mapa'})
        self.assertLess(home.index('</section>'), home.index('mapcard')); self.assertLess(home.index('mapcard'), home.index('<h2>y'))


if __name__ == '__main__':
    unittest.main()
