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
            self.assertEqual(sum(1 for c in calls if c == ('POST', '/charts')), 5)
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
