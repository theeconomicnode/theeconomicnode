"""Tests for datawrapper.py (no network): python3 -m unittest discover -s tools/distribute -p 'test_*.py'"""
import json, os, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datawrapper as D


class Specs(unittest.TestCase):
    def test_all_specs_pass(self):
        self.assertEqual(D.check(), 0)

    def test_data_is_the_published_columns_only(self):
        spec = D.load_specs()['does-anyone-price-in-bitcoin'][0]
        data = D.chart_csv('does-anyone-price-in-bitcoin', spec).splitlines()
        self.assertEqual(data[0].split(',')[0], 'Year')
        self.assertEqual(len(data[1].split(',')), len(spec['columns']))
        self.assertTrue(data[1].startswith('2014,'))

    def test_bad_spec_caught(self):
        sj = D.study_json('does-anyone-price-in-bitcoin')
        errs = D.check_chart('does-anyone-price-in-bitcoin', {'file': 'trend.svg', 'type': 'pie', 'title': 'x',
                                                              'columns': ['year', 'nope'], 'labels': ['a']}, sj)
        self.assertTrue(any('type pie' in e for e in errs))
        self.assertTrue(any('nope' in e for e in errs))
        self.assertTrue(any('must match' in e for e in errs))

    def test_json_source_values_are_the_published_ones(self):
        slug = 'big-bitcoin-coins-move-faster-but-the-gap-has-narrowed'
        res = json.load(open(os.path.join(D.q.ROOT, 'studies', slug, 'data', 'p009c_results.json')))
        spec = next(c for c in D.load_specs()[slug] if c['file'] == 'heldout.svg')
        rows = D.json_rows(slug, spec)
        self.assertEqual(rows[-1], ['2026 (held out)', f"{res['turnover']['heldout_2026']['b8']:.1f}"])

    def test_json_paths_blank_and_list_filters(self):
        slug = 'small-bitcoin-coins-are-spent-more-often'
        hz = next(c for c in D.load_specs()[slug] if c['file'] == 'hazard.svg')
        self.assertEqual(D.json_rows(slug, hz)[-1][1], '')          # left out on the page, left empty here
        spec = {'file': 'spec.svg', 'source': 'data/results016c-q.json', 'rows': ['x'],
                'columns': ['{label}', 'sensitivity.specs.bands=primary6&min_size=dec>=3&base=2013-16.share_accounted']}
        self.assertEqual(D.json_rows(slug, spec)[0][1], '0.539')

    def test_bad_json_path_caught(self):
        slug = 'small-bitcoin-coins-are-spent-more-often'
        sj = D.study_json(slug)
        bad = {'file': 'count.svg', 'type': 'd3-lines', 'title': 'x', 'source': 'outputs/series.json',
               'rows': ['2014'], 'columns': ['{label}', 'count_small.{row}.nope'], 'labels': ['a', 'b']}
        self.assertTrue(any('no key nope' in e for e in D.check_chart(slug, bad, sj)))
        bad['source'] = '../../site.json'
        self.assertTrue(any('published file' in e for e in D.check_chart(slug, bad, sj)))

    def test_sync_creates_once_then_skips(self):
        calls = []

        def fake(method, path, token, body=None, ctype=''):
            calls.append((method, path))
            if method == 'POST' and path == '/charts':
                return {'id': f'c{len(calls)}'}
            if path.endswith('/publish'):
                return {'data': {'publicUrl': 'https://datawrapper.dwcdn.net/x/1/'}}
            return {}
        with tempfile.TemporaryDirectory() as st, mock.patch.object(D, 'call', fake), \
                mock.patch.dict(os.environ, {'DATAWRAPPER_TOKEN': 't', 'DATAWRAPPER_ENABLED': ''}):
            self.assertEqual(D.sync(st), 0)
            n = len(calls)
            self.assertEqual(sum(1 for c in calls if c == ('POST', '/charts')), sum(len(v) for v in D.load_specs().values()))
            self.assertEqual(D.sync(st), 0)
            self.assertEqual(len(calls), n)       # unchanged: nothing sent again
            rec = json.load(open(os.path.join(st, 'datawrapper', 'does-anyone-price-in-bitcoin', 'trend.json')))
            self.assertTrue(rec['public_url'].startswith('https://'))

    def test_no_token_does_nothing(self):
        with mock.patch.dict(os.environ, {'DATAWRAPPER_TOKEN': ''}), mock.patch.object(D, 'call') as c:
            self.assertEqual(D.sync(tempfile.mkdtemp()), 0)
            c.assert_not_called()


if __name__ == '__main__':
    unittest.main()
