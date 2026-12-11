"""Tests for zenodo_deposit.py (no network)."""
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zenodo_deposit as Z  # noqa: E402


def make_root(root, doi=None, kind='study', published=True):
    os.makedirs(os.path.join(root, 'studies', 'a', 'data'))
    json.dump({'studies': [{'id': '1', 'slug': 'a', 'kind': kind, 'title': 'A?', 'published': published,
                            'date': '2026-12-10', 'version': '1.0', 'doi': doi}]}, open(os.path.join(root, 'studies.json'), 'w'))
    sj = {'id': '1', 'slug': 'a', 'title': 'A?', 'version': '1.0', 'date': '2026-12-10'}
    if doi: sj['doi'] = doi
    json.dump(sj, open(os.path.join(root, 'studies', 'a', 'study.json'), 'w'))
    json.dump({'title': 'A? (v1.0)', 'creators': [{'name': 'The Economic Node'}], 'doi': 'x'},
              open(os.path.join(root, 'studies', 'a', 'zenodo.json'), 'w'))
    open(os.path.join(root, 'studies', 'a', 'data', 'x.csv'), 'w').write('a\n1\n')


class FakeZenodo:
    def __init__(self, fail_publish=False):
        self.calls, self.fail_publish = [], fail_publish

    def call(self, method, url, body=None, raw=None):
        self.calls.append((method, url, body if body is not None else (len(raw) if raw else None)))
        if method == 'POST' and url == '/api/deposit/depositions':
            return {'id': 7, 'links': {'bucket': 'https://zenodo.org/api/files/b'}, 'files': []}
        if method == 'GET' and url == '/api/deposit/depositions/7':
            return {'id': 7, 'links': {'bucket': 'https://zenodo.org/api/files/b'}, 'files': [{'filename': 'a.zip'}]}
        if url.endswith('/actions/publish'):
            if self.fail_publish:
                raise RuntimeError('boom')
            return {'doi': '10.5281/zenodo.8', 'conceptdoi': '10.5281/zenodo.6', 'links': {'html': 'https://zenodo.org/records/8'}}
        return {}


class ZenodoTests(unittest.TestCase):
    def test_deposits_once_and_records(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            make_root(root)
            z = FakeZenodo()
            done = Z.deposit(root, state, z, log=lambda *_: None)
            self.assertEqual(done[0]['doi'], '10.5281/zenodo.8')
            meta = [c[2] for c in z.calls if c[0] == 'PUT' and c[1] == '/api/deposit/depositions/7'][0]['metadata']
            self.assertNotIn('doi', meta)                       # Zenodo assigns it
            self.assertEqual(meta['creators'], [{'name': 'The Economic Node'}])
            self.assertEqual(Z.deposit(root, state, FakeZenodo(), log=lambda *_: None), [])  # never twice

    def test_failed_publish_reuses_the_draft(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            make_root(root)
            with self.assertRaises(RuntimeError):
                Z.deposit(root, state, FakeZenodo(fail_publish=True), log=lambda *_: None)
            z = FakeZenodo()
            Z.deposit(root, state, z, log=lambda *_: None)
            self.assertNotIn(('POST', '/api/deposit/depositions', {}), z.calls)  # no second deposit
            self.assertFalse(any(c[0] == 'PUT' and 'files/b' in c[1] for c in z.calls))  # file already uploaded

    def test_skips_studies_with_doi_unpublished_or_methods_notes(self):
        for kw in ({'doi': '10.5281/zenodo.1'}, {'published': False}, {'kind': 'methods-note'}):
            with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
                make_root(root, **kw)
                self.assertEqual(Z.todo(root, state), [])

    def test_zip_has_the_package(self):
        with tempfile.TemporaryDirectory() as root:
            make_root(root)
            name, data = Z.package_zip(root, 'a')
            import io, zipfile
            self.assertEqual(name, 'a.zip')
            self.assertIn('a/data/x.csv', zipfile.ZipFile(io.BytesIO(data)).namelist())

    def test_apply_writes_doi_back(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            make_root(root)
            Z.save(state, 'a', '1.0', {'doi': '10.5281/zenodo.8', 'concept_doi': '10.5281/zenodo.6'})
            from unittest import mock
            fake_meta = mock.MagicMock(); fake_meta.outputs.return_value = {'zenodo.json': '{}\n', 'CITATION.cff': 'cff\n'}
            with mock.patch.dict(sys.modules, {'zenodo_meta': fake_meta}):
                self.assertEqual(Z.apply(root, state, log=lambda *_: None), ['a'])
            sj = json.load(open(os.path.join(root, 'studies', 'a', 'study.json')))
            self.assertEqual((sj['doi'], sj['concept_doi']), ('10.5281/zenodo.8', '10.5281/zenodo.6'))
            self.assertEqual(json.load(open(os.path.join(root, 'studies.json')))['studies'][0]['doi'], '10.5281/zenodo.8')
            self.assertEqual(Z.apply(root, state, log=lambda *_: None), [])


if __name__ == '__main__':
    unittest.main()
