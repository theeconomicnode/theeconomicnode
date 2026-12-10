"""Tests for tools/reuse.py and tools/distribute/repro_notebook.py (no network): python3 -m unittest tools/test_reuse.py"""
import json, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'distribute'))
import reuse, repro_notebook  # noqa: E402

SITE = {'name': 'The Economic Node', 'base_url': 'https://theeconomicnode.com'}
README = """# Data

## t.csv

| Column | Meaning |
|---|---|
| day | UTC date |
| a_1 … a_100 | count at each unit |
| n | outputs |

## other.csv

| Column | Meaning |
|---|---|
| n | something else |
"""


def study(root, slug='s', doi=None):
    d = os.path.join(root, 'studies', slug)
    os.makedirs(os.path.join(d, 'data')); os.makedirs(os.path.join(d, 'outputs')); os.makedirs(os.path.join(d, 'code'))
    sj = {'id': '3', 'slug': slug, 'title': 'T & co?', 'version': '1.0', 'date': '2026-12-10', 'short_answer': 'Fifty percent of x.',
          'does_not_show': 'Not y.', 'keywords': ['k1'], 'period': '2010-2026',
          'key_chart': {'file': 'c.svg', 'figure': 'f1', 'caption': 'Cap', 'alt': 'Alt'}}
    if doi: sj['doi'] = doi
    json.dump(sj, open(os.path.join(d, 'study.json'), 'w'))
    open(os.path.join(d, 'data', 'README.md'), 'w').write(README)
    open(os.path.join(d, 'data', 't.csv'), 'w').write('day,a_1,a_100,n,label\n2026-01-01,1,2,3.5,x\n')
    open(os.path.join(d, 'outputs', 'c.svg'), 'w').write('<svg/>')
    open(os.path.join(d, 'outputs', 'c.csv'), 'w').write('a\n1\n')
    open(os.path.join(d, 'code', 'rebuild.py'), 'w').write('')
    reg = {'studies': [{'id': '3', 'slug': slug, 'kind': 'study', 'title': 'T & co?', 'published': True, 'date': '2026-12-10', 'version': '1.0'}]}
    json.dump(reg, open(os.path.join(root, 'studies.json'), 'w'))
    return reg


class ReuseTests(unittest.TestCase):
    def test_citation_files(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root, doi='10.5281/zenodo.9')
            out = os.path.join(root, 'out')
            reuse.citation_files(root, SITE, reg['studies'][0], out)
            bib = open(os.path.join(out, 'cite.bib')).read()
            self.assertIn('@techreport{economicnode3v10,', bib)
            self.assertIn('@misc{economicnode3v10data,', bib)      # the dataset is citable on its own
            self.assertIn('T \\& co?', bib)
            self.assertIn('doi = {10.5281/zenodo.9}', bib)
            ris = open(os.path.join(out, 'cite.ris'), newline='').read()
            self.assertIn('TY  - RPRT\r\n', ris); self.assertIn('TY  - DATA\r\n', ris); self.assertIn('DO  - 10.5281/zenodo.9', ris)

    def test_column_meanings_ranges_and_sections(self):
        m = reuse.column_meanings(README, 't.csv', ['day', 'a_1', 'a_100', 'n', 'label'])
        self.assertEqual(m['a_1'], 'count at each unit'); self.assertEqual(m['a_100'], 'count at each unit')
        self.assertEqual(m['n'], 'outputs')                    # not the other file's meaning
        self.assertNotIn('label', m)

    def test_data_package(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root)
            out = os.path.join(root, 'o'); os.makedirs(out)
            _, ex = reuse.data_package(root, SITE, reg['studies'][0], json.load(open(os.path.join(root, 'studies/s/study.json'))),
                                       'data/s/v1', out, ['t.csv'], 'cite me')
            pkg = json.load(open(os.path.join(out, 'datapackage.json')))
            f = {x['name']: x for x in pkg['resources'][0]['schema']['fields']}
            self.assertEqual((f['day']['type'], f['a_1']['type'], f['n']['type'], f['label']['type']), ('date', 'integer', 'number', 'string'))
            self.assertEqual(pkg['licenses'][0]['name'], 'CC0-1.0')
            self.assertIn('read_parquet', ex['duckdb_sql']); self.assertIn('read.csv', ex['r'])
            self.assertIn('## Examples', open(os.path.join(out, 'README.md')).read())

    def test_charts_index(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root)
            sys.path.insert(0, HERE)
            import corpus
            idx = reuse.charts_index(root, SITE, reg, corpus.embed_charts, corpus.chart_stem)
            c = idx['charts'][0]
            self.assertEqual(c['embedSvg'], 'https://theeconomicnode.com/research/s/embed/c.svg')
            self.assertEqual(c['data'], 'https://theeconomicnode.com/research/s/outputs/c.csv')
            self.assertIn('CC BY 4.0', c['credit'])


class NotebookTests(unittest.TestCase):
    def test_committed_notebooks_are_current(self):
        root = os.path.dirname(HERE)
        for s in repro_notebook.published(root):
            p = os.path.join(root, 'notebooks', f'{s["slug"]}.ipynb')
            self.assertTrue(os.path.isfile(p), p)
            self.assertEqual(open(p, encoding='utf-8').read(), repro_notebook.text(repro_notebook.build(root, s)),
                             f'{p} out of date: python3 tools/distribute/repro_notebook.py write')

    def test_colab_only_on_the_pilot_and_no_own_analysis(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root)
            nb = repro_notebook.text(repro_notebook.build(root, reg['studies'][0]))
            self.assertNotIn('colab', nb.lower())
            self.assertIn('code/rebuild.py', nb); self.assertIn('What this does not show', nb)
            out = os.path.join(root, 'k')
            url = repro_notebook.kaggle_folder(root, reg['studies'][0], out, 'theeconomicnode', 'economic-node-s')
            meta = json.load(open(os.path.join(out, 'kernel-metadata.json')))
            self.assertEqual(url, 'https://www.kaggle.com/code/' + meta['id'])
            self.assertTrue(meta['enable_internet']); self.assertEqual(meta['dataset_sources'], ['theeconomicnode/economic-node-s'])


if __name__ == '__main__':
    unittest.main()
