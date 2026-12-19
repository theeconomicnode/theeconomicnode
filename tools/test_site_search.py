"""Tests for tools/site_search.py. Run: python3 -m unittest tools/test_site_search.py"""
import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_search as SS  # noqa: E402


def page(title, desc, body='', badge='', noindex=False, lang='en-GB'):
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    return (f'<html lang="{lang}"><head><title>{title} | X</title><meta name="description" content="{desc}">{robots}</head>'
            f'<body><main>{badge}<h1>{title}</h1>{body}</main></body></html>')


class SiteSearchTests(unittest.TestCase):
    def build(self, files):
        d = tempfile.mkdtemp()
        for rel, doc in files.items():
            os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
            open(os.path.join(d, rel), 'w', encoding='utf-8').write(doc)
        SS.build(d)
        return d, {r['u']: r for r in json.load(open(os.path.join(d, 'search-index.json')))['items']}

    def test_what_is_indexed(self):
        gl = ('<section class="term" id="turnover"><h2>Turnover<a class="perm" href="#turnover">#</a></h2>'
              '<p class="tags">x</p><p class="plain">How often coins move.</p></section>')
        d, idx = self.build({
            'index.html': page('Home', 'The home page'),
            'research/fees/index.html': page('Fees', 'A study of fees'),
            'research/fees/materials/index.html': page('Materials', 'Files'),     # subpage: left out
            'research/fees/v1.0/index.html': page('Old', 'Old', noindex=True),    # noindex: left out
            'methods/notes/cite/index.html': page('Cite us', 'How to cite', badge='<span class="badge b-guide">Guide</span>'),
            'charts/fees-one/index.html': page('A chart', 'A chart of fees'),
            'glossary/index.html': page('Definitions', 'Terms', body=gl),
            'es/index.html': page('Inicio', 'Pagina', lang='es'),                 # translated: left out
            's/1/index.html': page('Redirect', 'Redirect'),
            'search/index.html': page('Search', 'Search', noindex=True)})
        self.assertEqual(idx['/research/fees/']['k'], 'Study')
        self.assertEqual(idx['/methods/notes/cite/']['k'], 'Guide')
        self.assertEqual(idx['/charts/fees-one/']['k'], 'Chart')
        self.assertEqual(idx['/glossary/#turnover']['k'], 'Definition')
        self.assertEqual(idx['/glossary/#turnover']['d'], 'How often coins move.')
        for gone in ('/research/fees/materials/', '/research/fees/v1.0/', '/es/', '/s/1/', '/search/'):
            self.assertNotIn(gone, idx)
        self.assertEqual(SS.check(d), [])

    def test_check_finds_a_dead_record(self):
        d, _ = self.build({'index.html': page('Home', 'The home page')})
        p = os.path.join(d, 'search-index.json')
        j = json.load(open(p)); j['items'].append({'u': '/gone/', 't': 'x', 'd': 'x', 'k': 'Page'})
        json.dump(j, open(p, 'w'))
        self.assertTrue(any('points nowhere' in e for e in SS.check(d)))


if __name__ == '__main__':
    unittest.main()
