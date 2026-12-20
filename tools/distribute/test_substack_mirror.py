"""Tests for the Substack copy of the weekly digest (tools/distribute/substack_mirror.py)."""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import substack_mirror as M  # noqa: E402

DIGEST = ('Subject: The Economic Node this week: 1 new publication\n\nIntro.\n\n'
          '![A chart](https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/trend.svg)\n\n'
          '![No card](https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/outputs/nope.svg)\n\nEnd.')


class FakeApi:
    def __init__(self): self.posts = []; self.drafts = []; self.published = []
    def get_drafts(self, **kw): return [d for d in self.drafts if d['id'] not in self.published]
    def create_draft_from_markdown(self, **kw):
        self.posts.append(kw); d = {'id': len(self.drafts) + 1, 'draft_title': kw['title']}; self.drafts.append(d)
        return {'draft': d}
    def prepublish_draft(self, i): return {}
    def publish_draft(self, i, send=True):
        self.published.append(i); return {'canonical_url': f'https://x.substack.com/p/{i}', 'send': send}


class Connect(unittest.TestCase):
    def test_unavailable_is_retried_then_works(self):
        import types
        calls = []
        class Api:
            def __init__(self, **kw):
                calls.append(1)
                if len(calls) < 3:
                    raise RuntimeError('Requested publication is unavailable: x')
        sub = types.ModuleType('substack'); sub.Api = Api
        old, oldw, oldt = sys.modules.get('substack'), M.UNAVAILABLE_WAITS, M.time.sleep
        sys.modules['substack'] = sub; M.UNAVAILABLE_WAITS = (1, 1, 1); M.time.sleep = lambda s: None
        try:
            self.assertIsInstance(M.connect('abc', 'https://x.substack.com'), Api)
            self.assertEqual(len(calls), 3)
        finally:
            M.UNAVAILABLE_WAITS, M.time.sleep = oldw, oldt
            sys.modules.pop('substack') if old is None else sys.modules.__setitem__('substack', old)

    def test_unavailable_detector(self):
        self.assertTrue(M.unavailable(RuntimeError('Requested publication is unavailable: u')))
        self.assertFalse(M.unavailable(RuntimeError('Just a moment')))


class Mirror(unittest.TestCase):
    def test_prepare_swaps_svg_for_png_card_and_keeps_text(self):
        title, md = M.prepare(DIGEST)
        self.assertEqual(title, 'The Economic Node this week: 1 new publication')
        self.assertIn('/research/does-anyone-price-in-bitcoin/cards/trend.png', md)
        self.assertNotIn('.svg', md)
        self.assertIn('Intro.', md); self.assertIn('End.', md)

    def test_digests_not_copied_when_each_study_is_posted(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'digest'))
            for day in ('2026-12-14', '2026-12-21'):
                open(os.path.join(d, 'digest', f'{day}.md'), 'w').write(DIGEST)
            env = {'SUBSTACK_ENABLED': 'true', 'SUBSTACK_COOKIE': 'abc', 'SUBSTACK_PUBLICATION_URL': 'https://x.substack.com'}
            old = {k: os.environ.get(k) for k in env}; os.environ.update(env)
            try:
                api = FakeApi()
                M.main(['--state', d], api=api, today=dt.date(2026, 12, 21))
                self.assertEqual(len(api.posts), 0)                  # each study has its own post: digests not copied
                M.main(['--state', d], api=api, today=dt.date(2026, 12, 22))
                self.assertEqual(len(api.posts), 0)
                rec = json.load(open(os.path.join(d, 'digest', 'substack.json')))
                self.assertEqual(rec['_start'], '2026-12-21')
            finally:
                for k, v in old.items():
                    os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def test_backfill_one_a_day_oldest_first_then_digest_not_duplicated(self):
        pubs = [{'id': f'study:s{i}:v1', 'kind': 'study', 'title': f'Study {i}', 'date': f'2026-12-1{i}',
                 'url': f'https://theeconomicnode.com/research/s{i}/', 'question': 'Q?', 'finding': 'F.',
                 'version': 1, 'chart': None} for i in (2, 1)]
        api, rec = FakeApi(), {}
        self.assertEqual(M.backfill_one('.', rec, api, False, dt.date(2026, 12, 16), pubs=sorted(pubs, key=lambda x: x['date'])), 'study:s1:v1')
        self.assertEqual(len(api.posts), 1)
        self.assertEqual(api.posts[0]['title'], 'Study 1')
        self.assertNotIn('subscribed', api.posts[0]['markdown'])
        M.backfill_one('.', rec, api, False, dt.date(2026, 12, 17), pubs=pubs)
        self.assertIsNone(M.backfill_one('.', rec, api, False, dt.date(2026, 12, 18), pubs=pubs))
        self.assertEqual(len(api.posts), 2)
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'digest'))
            open(os.path.join(d, 'digest', '2026-12-21.md'), 'w').write(DIGEST)
            json.dump({'study:s1:v1': {'date': '2026-12-21'}}, open(os.path.join(d, 'digest', 'sent.json'), 'w'))
            json.dump(dict(rec, _start='2026-12-16'), open(os.path.join(d, 'digest', 'substack.json'), 'w'))
            env = {'SUBSTACK_ENABLED': 'true', 'SUBSTACK_COOKIE': 'abc', 'SUBSTACK_PUBLICATION_URL': 'https://x.substack.com'}
            old = {k: os.environ.get(k) for k in env}; os.environ.update(env)
            try:
                M.main(['--state', d], api=api, today=dt.date(2026, 12, 21))
                self.assertEqual(len(api.posts), 2)                  # its only study was already posted
            finally:
                for k, v in old.items():
                    os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def test_retry_only_on_cloudflare_check(self):
        calls = []
        def flaky():
            calls.append(1)
            if len(calls) < 3:
                raise RuntimeError('APIError(code=403): <title>Just a moment...</title>')
            return 'ok'
        self.assertEqual(M.retry(flaky, waits=(1, 1, 1), sleep=lambda s: None), 'ok')
        def broken():
            raise RuntimeError('APIError(code=401): not signed in')
        with self.assertRaises(RuntimeError):
            M.retry(broken, waits=(1,), sleep=lambda s: None)

    def test_failed_publish_reuses_the_draft(self):
        api = FakeApi()
        api.drafts.append({'id': 7, 'draft_title': 'Study 1'})          # left by a run whose publish was refused
        out = M.publish(api, 'Study 1', 'md', 'sub', send=False)
        self.assertEqual(out['draft']['id'], 7)
        self.assertEqual(api.posts, [])
        self.assertFalse(out['publish']['send'])

    def test_refused_draft_list_does_not_stop_the_post(self):
        api = FakeApi()
        def refuse(**kw):
            if kw.get('limit'): raise RuntimeError('APIError(code=400): Invalid value')
            return []
        api.get_drafts = refuse
        out = M.publish(api, 'Study 2', 'md', 'sub', send=False)
        self.assertEqual(len(api.posts), 1)
        self.assertIn(out['draft']['id'], api.published)

    def test_full_article_and_refresh_of_short_post(self):
        pubs = [p for p in __import__('digest').publications() if p['id'].startswith('study:does-anyone-price-in-bitcoin')]
        md = M.body_for(pubs[0])
        self.assertIn('## In 30 seconds', md)
        self.assertIn('/cards/trend.png', md)
        self.assertIn('Evidence, data and method are on the site', md)
        self.assertNotIn('<', md.replace('<-', ''))
        calls = []
        class Api(FakeApi):
            def update_draft_from_markdown(self, pid, md, **kw): calls.append(('update', pid)); return {}
        api = Api()
        rec = {'backfill': {pubs[0]['id']: {'posted': '2026-12-16', 'url': 'x', 'id': 42}}}
        M.refresh_old(rec, api, pubs, False)
        self.assertEqual(calls, [('update', 42)])
        self.assertEqual(api.published, [42])
        self.assertEqual(rec['backfill'][pubs[0]['id']]['format'], M.FORMAT)
        M.refresh_old(rec, api, pubs, False)                   # once only
        self.assertEqual(len(calls), 1)

    def test_refresh_only_updates_in_place_without_new_post_or_email(self):
        pid = 'study:does-anyone-price-in-bitcoin:v1.0'
        sends, calls = [], []
        class Api(FakeApi):
            def get_published_posts(self, **kw):     # python-substack 0.11.0 returns Substack's raw JSON object
                return {'posts': [{'id': 7, 'slug': 'does-anyone-price-in-bitcoin', 'title': 'x'}], 'total': 1}
            def update_draft_from_markdown(self, i, md, **kw): calls.append(i); return {}
            def publish_draft(self, i, send=True): sends.append(send); return super().publish_draft(i, send)
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'digest'))
            json.dump({'_start': '2026-12-16', 'backfill': {pid: {'posted': '2026-12-16', 'url': 'does-anyone-price-in-bitcoin'}}},
                      open(os.path.join(d, 'digest', 'substack.json'), 'w'))
            env = {'SUBSTACK_ENABLED': 'true', 'SUBSTACK_COOKIE': 'abc', 'SUBSTACK_PUBLICATION_URL': 'https://x.substack.com'}
            old = {k: os.environ.get(k) for k in env}; os.environ.update(env)
            try:
                api = Api()
                self.assertEqual(M.main(['--state', d, '--refresh-only'], api=api, today=dt.date(2026, 12, 16)), 0)
                self.assertEqual((calls, sends, api.posts), ([7], [False], []))   # in place, no email, nothing new
                rec = json.load(open(os.path.join(d, 'digest', 'substack.json')))
                self.assertEqual(rec['backfill'][pid]['format'], M.FORMAT)
                self.assertEqual(len(rec['backfill']), 1)
            finally:
                for k, v in old.items():
                    os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def test_as_list_shapes(self):
        p = {'id': 1}
        for resp in ([p], {'posts': [p], 'total': 1}, json.dumps({'posts': [p]}), {'posts': [p, 'junk']}):
            self.assertEqual(M.as_list(resp), [p])
        for resp in (None, {}, 'not json', {'error': 'x'}):
            self.assertEqual(M.as_list(resp), [])

    def test_off_by_default(self):
        os.environ.pop('SUBSTACK_ENABLED', None)
        self.assertEqual(M.main(['--state', tempfile.gettempdir()]), 0)


if __name__ == '__main__':
    unittest.main()
