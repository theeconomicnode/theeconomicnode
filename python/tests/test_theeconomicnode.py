"""Tests for the theeconomicnode package and its release script (no network)."""
import json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'src'))
sys.path.insert(0, os.path.dirname(HERE))
import theeconomicnode as ten  # noqa: E402
import prepare  # noqa: E402

B = 'https://theeconomicnode.com'
FILES = {
    f'{B}/data/index.json': {'studies': [{'study': f'{B}/research/a-study/', 'title': 'A study?', 'apiVersion': 'v1',
                                          'index': f'{B}/data/a-study/v1/index.json', 'facts': f'{B}/data/a-study/facts.json'}]},
    f'{B}/data/a-study/v1/index.json': {'title': 'A study?', 'citation': 'The Economic Node (2026). A study? https://doi.org/10.5281/zenodo.1',
                                        'datapackage': f'{B}/data/a-study/v1/datapackage.json',
                                        'files': [{'name': 'main', 'csv': f'{B}/data/a-study/v1/main.csv'},
                                                  {'name': 'other', 'csv': f'{B}/data/a-study/v1/other.csv'}]},
    f'{B}/data/a-study/v1/datapackage.json': {'name': 'economic-node-a-study'},
    f'{B}/data/a-study/facts.json': {'finding': 'Yes.'},
    f'{B}/data/a-study/v1/main.csv': 'day,n\n2026-01-01,3\n2026-01-02,4\n',
    f'{B}/data/a-study/v1/other.csv': 'x\n1\n',
}


def fake_get(url):
    v = FILES[url]
    return (v if isinstance(v, str) else json.dumps(v)).encode('utf-8')


class Package(unittest.TestCase):
    def setUp(self):
        self.real, ten._get = ten._get, fake_get

    def tearDown(self):
        ten._get = self.real

    def test_lists_and_describes_studies(self):
        self.assertEqual([s['slug'] for s in ten.studies()], ['a-study'])
        self.assertEqual(ten.page('a-study'), f'{B}/research/a-study/')
        self.assertEqual(ten.page(f'{B}/research/a-study/'), f'{B}/research/a-study/')  # a page URL works too
        self.assertEqual(ten.files('a-study'), ['main', 'other'])
        self.assertIn('zenodo', ten.cite('a-study'))
        self.assertEqual(ten.datapackage('a-study')['name'], 'economic-node-a-study')
        self.assertEqual(ten.facts('a-study')['finding'], 'Yes.')

    def test_load_without_pandas(self):
        rows = ten.load('a-study', as_frame=False)
        self.assertEqual(rows, [{'day': '2026-01-01', 'n': '3'}, {'day': '2026-01-02', 'n': '4'}])
        self.assertEqual(ten.load('a-study', 'other', as_frame=False), [{'x': '1'}])

    def test_load_with_pandas_when_installed(self):
        try:
            import pandas  # noqa: F401
        except ImportError:
            self.skipTest('pandas not installed')
        df = ten.load('a-study')
        self.assertEqual(list(df.columns), ['day', 'n'])
        self.assertEqual(int(df['n'].sum()), 7)

    def test_unknown_names_say_what_exists(self):
        with self.assertRaises(KeyError) as e:
            ten.load('nope')
        self.assertIn('a-study', str(e.exception))
        with self.assertRaises(KeyError) as e:
            ten.load('a-study', 'nope')
        self.assertIn('main, other', str(e.exception))


class Prepare(unittest.TestCase):
    def test_version_and_readme_follow_published_studies(self):
        root = os.path.dirname(os.path.dirname(HERE))
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, 'pkg')
            v = prepare.prepare(out, root)
            n = len(prepare.published(root))
            self.assertEqual(v, f'0.1.{n}')
            init = open(os.path.join(out, 'src', 'theeconomicnode', '__init__.py'), encoding='utf-8').read()
            self.assertIn(f"__version__ = '{v}'", init)
            readme = open(os.path.join(out, 'README.md'), encoding='utf-8').read()
            self.assertNotIn('<!-- studies -->', readme)
            for s in prepare.published(root):
                self.assertIn(f'https://theeconomicnode.com/research/{s["slug"]}/', readme)
            self.assertFalse(os.path.exists(os.path.join(out, 'prepare.py')))


if __name__ == '__main__':
    unittest.main()
