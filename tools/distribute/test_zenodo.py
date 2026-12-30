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

    def test_new_version_with_an_older_doi_is_deposited_and_the_old_doi_moves_to_supersedes(self):
        class Rec:
            def __init__(self, version): self.v = version
            def call(self, method, url, body=None, raw=None):
                return {'metadata': {'version': self.v}}
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            make_root(root, doi='10.5281/zenodo.5')
            Z.save(state, 'a', '0.9', {'slug': 'a', 'version': '0.9', 'doi': '10.5281/zenodo.5'})
            self.assertEqual(Z.todo(root, state), [])                       # no client: unchanged behaviour
            self.assertEqual(Z.todo(root, state, Rec('1.0')), [])           # Zenodo already holds this version
            self.assertEqual(len(Z.todo(root, state, Rec('0.9'))), 1)       # Zenodo holds an earlier one
            Z.save(state, 'a', '1.0', {'slug': 'a', 'version': '1.0', 'doi': '10.5281/zenodo.8'})
            self.assertEqual(Z.todo(root, state, Rec('0.9')), [])           # already deposited
            from unittest import mock
            fake_meta = mock.MagicMock(); fake_meta.outputs.return_value = {'zenodo.json': '{}\n', 'CITATION.cff': 'cff\n'}
            with mock.patch.dict(sys.modules, {'zenodo_meta': fake_meta}):
                self.assertEqual(Z.apply(root, state, log=lambda *_: None), ['a'])
            sj = json.load(open(os.path.join(root, 'studies', 'a', 'study.json')))
            self.assertEqual(sj['doi'], '10.5281/zenodo.8')
            self.assertEqual(sj['supersedes'], [{'version': '0.9', 'doi': '10.5281/zenodo.5'}])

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

    def test_apply_refreshes_studies_that_cite_the_new_doi(self):
        import types
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as state:
            make_root(root)
            reg_p = os.path.join(root, 'studies.json')
            reg = json.load(open(reg_p))
            for slug in ('b', 'c'):
                os.makedirs(os.path.join(root, 'studies', slug))
                json.dump({'slug': slug, 'version': '1.0', 'cites_a': slug == 'b'},
                          open(os.path.join(root, 'studies', slug, 'study.json'), 'w'))
                open(os.path.join(root, 'studies', slug, 'zenodo.json'), 'w').write('None' if slug == 'c' else '10.5281/zenodo.5')
                reg['studies'].insert(0, {'slug': slug, 'version': '1.0'})   # listed before the study they cite
            json.dump(reg, open(reg_p, 'w'))
            Z.save(state, 'a', '1.0', {'doi': '10.5281/zenodo.8', 'concept_doi': '10.5281/zenodo.6'})
            meta = types.SimpleNamespace(REG={'studies': []})

            def outputs(d):
                sj = json.load(open(os.path.join(d, 'study.json')))
                cited = next((s.get('doi') for s in meta.REG['studies'] if s['slug'] == 'a'), None) if sj.get('cites_a') else None
                return {'zenodo.json': str(cited)}
            meta.outputs = outputs
            from unittest import mock
            lines = []
            with mock.patch.dict(sys.modules, {'zenodo_meta': meta}):
                self.assertEqual(Z.apply(root, state, log=lines.append), ['a'])
            self.assertEqual(open(os.path.join(root, 'studies', 'b', 'zenodo.json')).read(), '10.5281/zenodo.8')
            self.assertTrue(any(l.startswith('b: deposit metadata refreshed') for l in lines))
            self.assertFalse(any(l.startswith('c: ') for l in lines))


class CommunityTests(unittest.TestCase):
    class Z:
        def __init__(self, answer): self.calls, self.answer = [], answer
        def call(self, method, url, body=None, raw=None):
            self.calls.append((method, url, body)); return self.answer

    def test_asks_for_the_current_record_with_review_and_an_escaped_note(self):
        with tempfile.TemporaryDirectory() as root:
            make_root(root, doi='10.5281/zenodo.42')
            z = self.Z({'processed': [{'community_id': 'c1', 'request_id': 'r9'}]})
            self.assertTrue(Z.request_community(root, z, 'a', 'some-group', 'A <b>note</b>', log=lambda *_: None))
            (method, url, body), = z.calls
            self.assertEqual((method, url), ('POST', '/api/records/42/communities'))
            c, = body['communities']
            self.assertEqual((c['id'], c['require_review']), ('some-group', True))
            self.assertEqual(c['comment']['payload'], {'content': 'A &lt;b&gt;note&lt;/b&gt;', 'format': 'html'})

    def test_refusal_is_reported_and_a_dry_run_sends_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            make_root(root, doi='10.5281/zenodo.42')
            z = self.Z({'errors': [{'community': 'some-group', 'message': 'no'}]})
            self.assertFalse(Z.request_community(root, z, 'a', 'some-group', log=lambda *_: None))
            self.assertNotIn('comment', z.calls[0][2]['communities'][0])
            z2 = self.Z({})
            self.assertTrue(Z.request_community(root, z2, 'a', 'some-group', dry=True, log=lambda *_: None))
            self.assertEqual(z2.calls, [])

    def test_needs_a_zenodo_doi_and_a_plain_community_id(self):
        with tempfile.TemporaryDirectory() as root:
            make_root(root)
            with self.assertRaises(SystemExit): Z.request_community(root, self.Z({}), 'a', 'some-group')
            with self.assertRaises(SystemExit): Z.request_community(root, self.Z({}), 'a', '../x')


class SyncTests(unittest.TestCase):
    class Rec:
        def __init__(self, title, version='1.0'):
            self.meta, self.calls = {'title': title, 'version': version, 'creators': [{'name': 'The Economic Node'}]}, []

        def call(self, method, url, body=None, raw=None):
            self.calls.append((method, url))
            if method == 'PUT':
                self.meta = body['metadata']
            return {'id': 8, 'metadata': self.meta} if method == 'GET' else {}

    def root(self, d):
        make_root(d, doi='10.5281/zenodo.8')
        zj = os.path.join(d, 'studies', 'a', 'zenodo.json')
        m = json.load(open(zj)); m['version'] = '1.0'; json.dump(m, open(zj, 'w'))

    def test_retitles_a_record_of_the_same_version(self):
        with tempfile.TemporaryDirectory() as d:
            self.root(d)
            z = self.Rec('Old title (v1.0)')
            self.assertEqual(Z.sync(d, z, log=lambda *_: None), ['a'])
            self.assertEqual(z.meta['title'], 'A? (v1.0)')
            self.assertEqual(z.meta['creators'], [{'name': 'The Economic Node'}])
            self.assertEqual([c[1].rsplit('/', 1)[-1] for c in z.calls], ['8', 'edit', '8', 'publish'])

    def test_leaves_matching_or_other_version_records_alone(self):
        for rec in (self.Rec('A? (v1.0)'), self.Rec('Old (v0.9)', version='0.9')):
            with tempfile.TemporaryDirectory() as d:
                self.root(d)
                self.assertEqual(Z.sync(d, rec, log=lambda *_: None), [])
                self.assertEqual([c[0] for c in rec.calls], ['GET'])

    def test_adds_links_to_and_from_later_studies_and_is_then_quiet(self):
        with tempfile.TemporaryDirectory() as d:
            self.root(d)
            # study b (published later, with a DOI) names a in related; a names b back
            reg = json.load(open(os.path.join(d, 'studies.json')))
            reg['studies'].append({'id': '2', 'slug': 'b', 'kind': 'study', 'published': True, 'date': '2026-12-20',
                                   'version': '1.0', 'doi': '10.5281/zenodo.20'})
            json.dump(reg, open(os.path.join(d, 'studies.json'), 'w'))
            os.makedirs(os.path.join(d, 'studies', 'b'))
            json.dump({'id': '2', 'slug': 'b', 'related': [{'study': '1', 'relation': 'builds_on'}]},
                      open(os.path.join(d, 'studies', 'b', 'study.json'), 'w'))
            sa = os.path.join(d, 'studies', 'a', 'study.json')
            sj = json.load(open(sa)); sj['related'] = [{'study': '2', 'relation': 'provides_context'}]; json.dump(sj, open(sa, 'w'))
            z = self.Rec('A? (v1.0)')
            z.meta['related_identifiers'] = [{'identifier': 'https://example.org/kept', 'relation': 'isCitedBy'}]
            self.assertEqual(Z.sync(d, z, log=lambda *_: None), ['a'])
            rel = {(r['relation'], r['identifier']) for r in z.meta['related_identifiers']}
            self.assertIn(('references', 'https://doi.org/10.5281/zenodo.20'), rel)
            self.assertIn(('isReferencedBy', 'https://doi.org/10.5281/zenodo.20'), rel)
            self.assertIn(('isCitedBy', 'https://example.org/kept'), rel)  # what Zenodo holds is kept
            z.calls = []
            self.assertEqual(Z.sync(d, z, log=lambda *_: None), [])  # in step: no edit, no loop
            self.assertEqual([c[0] for c in z.calls], ['GET'])

    def test_dry_run_changes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            self.root(d)
            z = self.Rec('Old title (v1.0)')
            self.assertEqual(Z.sync(d, z, dry=True, log=lambda *_: None), [])
            self.assertEqual([c[0] for c in z.calls], ['GET'])


if __name__ == '__main__':
    unittest.main()
