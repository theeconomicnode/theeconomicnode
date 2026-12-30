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

    def test_main_tables_in_a_subfolder(self):
        """The fees study offers its main tables, not only the price index, each explained by its own folder's README (Dec 30, 2026)."""
        slug, root = 'bitcoin-fees-weigh-most-on-small-transactions', os.path.dirname(HERE)
        files = reuse.data_tables(root, slug)
        self.assertEqual(files[0], 'p008/econ_fees.csv'); self.assertEqual(reuse.download_files(root, slug), files)
        rd = reuse.file_readme(root, slug, files[0])
        cols = reuse.csv_rows(os.path.join(root, 'studies', slug, 'data', files[0]))[0]
        self.assertEqual(set(reuse.column_meanings(rd, files[0].split('/')[-1], cols)), set(cols))
        self.assertIn('One row per UTC day', reuse.file_note(rd, files[1])); self.assertIn('consumer price index', reuse.file_note(reuse.file_readme(root, slug, files[2]), files[2]))

    def test_section_ends_at_the_next_heading_of_its_level(self):
        t = '## a.csv\n\none\n\n### detail\n\ntwo\n\n### b.csv\n\nthree\n\n## c\n\nfour\n'
        self.assertIn('two', reuse.readme_section(t, 'a.csv')); self.assertNotIn('four', reuse.readme_section(t, 'a.csv'))
        self.assertEqual(reuse.readme_section(t, 'x/b.csv').strip(), 'three'); self.assertEqual(reuse.readme_section(t, 'zz.csv'), '')

    def test_a_note_shared_by_several_files(self):
        self.assertEqual(reuse.file_note('- `a.csv`, `a.json`: recorded amounts, by day\n- `b.csv`: other\n', 'a.csv'), 'recorded amounts, by day')

    def test_rerun_guide_downloads_every_code_file_it_needs(self):
        """The guide's script stopped on a missing standalone.py (Dec 30, 2026): each code file it runs may import only files it downloads."""
        import re
        root = os.path.dirname(HERE)
        text = open(os.path.join(root, 'content', 'methods-notes', 'how-to-reproduce-a-study.html'), encoding='utf-8').read()
        slug = re.search(r'research/([a-z0-9-]+)', re.search(r'<pre>.*?</pre>', text, re.S).group(0)).group(1)
        code = os.path.join(root, 'studies', slug, 'code'); got = set(re.findall(r'([\w-]+)\.py', text))
        for f in sorted(got):
            p = os.path.join(code, f + '.py')
            if os.path.isfile(p):
                for m in re.findall(r'^\s*(?:import|from)\s+([\w]+)', open(p, encoding='utf-8').read(), re.M):
                    if os.path.isfile(os.path.join(code, m + '.py')): self.assertIn(m, got, f'{f}.py needs {m}.py')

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

    def test_note_lines_above_the_header_are_skipped(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root)
            d = os.path.join(root, 'studies/s/data')
            open(os.path.join(d, 'a_notes.csv'), 'w').write('# count-columns: n\nyear,band,n\n2009,<1,\n2010,1-2,7\n')
            out = os.path.join(root, 'o'); os.makedirs(out)
            parquet, ex = reuse.data_package(root, SITE, reg['studies'][0], json.load(open(os.path.join(root, 'studies/s/study.json'))),
                                             'data/s/v1', out, ['a_notes.csv', 't.csv'], 'cite me')
            pkg = json.load(open(os.path.join(out, 'datapackage.json')))
            self.assertEqual([x['name'] for x in pkg['resources'][0]['schema']['fields']], ['year', 'band', 'n'])
            self.assertEqual(reuse.csv_rows(os.path.join(d, 'a_notes.csv'))[0], ['year', 'band', 'n'])
            self.assertEqual(pkg['resources'][0]['dialect'], {'commentChar': '#'})
            self.assertEqual(reuse.plain_first(root, 's', ['a_notes.csv', 't.csv']), ['t.csv', 'a_notes.csv'])
            self.assertIn('/t.csv', ex['python']); self.assertNotIn('a_notes', ex['python'])   # examples use a file with no notes
            try:
                import pyarrow.parquet as pq
            except ImportError:
                return
            self.assertEqual(pq.read_table(os.path.join(out, 'a_notes.parquet')).column_names, ['year', 'band', 'n'])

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


    def test_finding_card_static_and_versioned(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root)
            self.assertIsNone(reuse.finding_card(root, SITE, reg['studies'][0], os.path.join(root, 'o')))  # no discovery: no card
            p = os.path.join(root, 'studies/s/study.json'); sj = json.load(open(p))
            sj['discovery'] = {'number': '50%', 'sentence': 'Half of x & y.'}; json.dump(sj, open(p, 'w'))
            img, snip = reuse.finding_card(root, SITE, reg['studies'][0], os.path.join(root, 'o'))
            self.assertTrue(img.endswith('/research/s/embed/finding-v1.0.svg'))
            svg = open(os.path.join(root, 'o/embed/finding-v1.0.svg')).read()
            self.assertIn('Half of x &amp; y.', svg); self.assertIn('What this does not show: Not y.', svg); self.assertIn('CC BY 4.0', svg)
            self.assertNotIn('<script', svg)
            self.assertIn('CC BY 4.0', open(os.path.join(root, 'o/embed/finding-v1.0-embed.txt')).read())

    def test_facts_badges_citations(self):
        with tempfile.TemporaryDirectory() as root:
            reg = study(root, doi='10.5281/zenodo.9'); e = reg['studies'][0]
            f = reuse.facts(root, SITE, e, {'url': 'https://theeconomicnode.com/research/s/', 'citation': 'cite me', 'version': '1.0'})
            self.assertEqual(f['doesNotShow'], 'Not y.'); self.assertEqual(f['version'], '1.0')
            txt = reuse.llms_full(SITE, [dict(f, source='https://theeconomicnode.com/research/s/', findings=[
                {'id': 'F1', 'text': 'Half.', 'kind': 'observation', 'evidence': 'confirmatory', 'test': 'T2', 'status': 'supported', 'url': 'u'}])], [])
            self.assertIn('F1 (observation; confirmatory, test T2; supported): Half.', txt); self.assertIn('What it does not show: Not y.', txt)
            self.assertIn('No study is published yet.', reuse.llms_full(SITE, [], []))
            self.assertIn('data: The Economic Node', reuse.badge_svg())
            self.assertIn('v1.0', reuse.version_badge_svg('1.0'))
            md = ' '.join(reuse.badge_markdown(SITE, e, '1.0'))
            self.assertIn('/badge/s-v1.0.svg', md); self.assertIn('/research/s/', md)
            tc = reuse.text_citations(SITE, e, json.load(open(os.path.join(root, 'studies/s/study.json'))))
            self.assertEqual(tc['APA'], 'The Economic Node. (2026). T & co? (Version 1.0) [Study]. https://doi.org/10.5281/zenodo.9')
            self.assertIn('"T & co?" Study, version 1.0.', tc['Chicago'])

    def test_spreadsheet_examples_zip_and_feed(self):
        ex = reuse.spreadsheet_examples('https://x/t.csv')
        self.assertEqual(ex['google_sheets'], '=IMPORTDATA("https://x/t.csv")'); self.assertIn('Web.Contents("https://x/t.csv")', ex['excel_power_query'])
        with tempfile.TemporaryDirectory() as root:
            import zipfile
            reg = study(root); e = reg['studies'][0]; sj = json.load(open(os.path.join(root, 'studies/s/study.json')))
            out = os.path.join(root, 'o'); os.makedirs(out)
            reuse.data_package(root, SITE, e, sj, 'data/s/v1', out, ['t.csv'], 'cite me')
            open(os.path.join(out, 't.csv'), 'w').write(open(os.path.join(root, 'studies/s/data/t.csv')).read())
            url = reuse.download_zip(root, SITE, e, sj, out, 'data/s/v1', 'cite me', ['t.csv'])
            self.assertEqual(url, reuse.download_url(SITE, e, sj))
            names = zipfile.ZipFile(os.path.join(out, 's-v1.0.zip')).namelist()
            for n in ('t.csv', 'README.md', 'datapackage.json', 'LICENSE.txt'):  # CITATION.cff too when the study has one
                self.assertIn(n, names)
            sj['changelog'] = [{'date': '2026-12-11', 'type': 'correction', 'text': 'Fixed z.'}]
            json.dump(sj, open(os.path.join(root, 'studies/s/study.json'), 'w'))
            atom, feed = reuse.data_feed(root, SITE, reg)
            types = [i['tags'][0] for i in feed['items']]
            self.assertIn('release', types); self.assertIn('correction', types)
            self.assertIn('<feed xmlns="http://www.w3.org/2005/Atom">', atom); self.assertIn('Fixed z.', atom)


class PackedTables(unittest.TestCase):
    """Studies that keep their tables packed or in a subfolder (#6, F17) get the same download and mirrors as the others."""
    def test_one_rule_for_download_archive_and_mirrors(self):
        import gzip, zipfile
        sys.path.insert(0, os.path.join(HERE, 'distribute'))
        import corpus, datasets
        with tempfile.TemporaryDirectory() as root:
            reg = study(root); e = reg['studies'][0]
            d = os.path.join(root, 'studies', 's', 'data')
            self.assertEqual(reuse.download_files(root, 's'), ['t.csv'])
            os.remove(os.path.join(d, 't.csv')); os.makedirs(os.path.join(d, 'postrun'))
            with open(os.path.join(d, 'result.json'), 'w') as f: f.write('{}')
            top = [f for f in os.listdir(d) if f.endswith('.csv')]
            for f in top: os.remove(os.path.join(d, f))
            self.assertEqual(reuse.download_files(root, 's'), [])      # JSON only: no download, so nothing links to one
            with open(os.path.join(d, 'postrun', 'm.csv'), 'w') as f: f.write('# count-columns: n\nmonth,n\n2015-01,4\n')
            with gzip.open(os.path.join(d, 'x.csv.gz'), 'wt') as f: f.write('day,n\n2020-01-01,1\n2020-01-02,2\n')
            files = reuse.download_files(root, 's')
            self.assertEqual([f for f in files if 'csv' in f], ['postrun/m.csv', 'x.csv.gz'])
            dist = os.path.join(root, 'dist'); top = corpus.data_api(root, SITE, reg, dist)
            sj = json.load(open(os.path.join(root, 'studies/s/study.json')))
            z = os.path.join(dist, reuse.download_url(SITE, e, sj)[len(SITE['base_url']) + 1:])
            with zipfile.ZipFile(z) as f:
                self.assertEqual(sorted(f.namelist()).count('README.md'), 1)
                self.assertTrue(set(files) <= set(f.namelist()))
            self.assertEqual(top['studies'], [])      # no endpoints promised that do not exist
            out = os.path.join(root, 'm')
            self.assertEqual(datasets.folder(root, e, out), ['m.csv', 'x.csv'])
            with open(os.path.join(out, 'x.csv')) as f: self.assertEqual(f.readline(), 'day,n\n')
            card = open(os.path.join(out, 'README.md')).read()
            self.assertIn('`m.csv`: 1 rows. Columns: month, n.', card); self.assertIn('`x.csv`: 2 rows. Columns: day, n.', card)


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
