import datetime as dt, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan as S

NOW = dt.datetime(2026, 12, 21, 12, 0, tzinfo=dt.timezone.utc)
ENV = {'BLUESKY_HANDLE': 'us.example', 'BLUESKY_APP_PASSWORD': 'x'}


def fake_get(url, params=None, headers=None, body=None):
    if 'createSession' in url:
        return {'accessJwt': 't', 'did': 'did:plc:us'}
    if 'listNotifications' in url:
        return {'notifications': [
            {'reason': 'reply', 'uri': 'at://did:plc:a/app.bsky.feed.post/r1', 'author': {'did': 'did:plc:a', 'handle': 'a.example'},
             'record': {'text': 'Nice chart', 'createdAt': '2026-12-21T10:00:00.000Z', 'reply': {'parent': {'uri': 'at://did:plc:us/app.bsky.feed.post/p1'}}}},
            {'reason': 'like', 'uri': 'x', 'author': {'did': 'did:plc:b', 'handle': 'b'}, 'record': {}},
            {'reason': 'reply', 'uri': 'at://did:plc:us/app.bsky.feed.post/self', 'author': {'did': 'did:plc:us', 'handle': 'us'}, 'record': {'text': 'own', 'createdAt': '2026-12-21T09:00:00Z'}},
            {'reason': 'mention', 'uri': 'at://did:plc:c/app.bsky.feed.post/m1', 'author': {'did': 'did:plc:c', 'handle': 'c.example'},
             'record': {'text': '@us what is this', 'createdAt': '2026-12-21T11:00:00Z'}}]}
    if 'getPosts' in url:
        return {'posts': [{'uri': 'at://did:plc:us/app.bsky.feed.post/p1', 'author': {'did': 'did:plc:us', 'handle': 'us.example'},
                           'record': {'text': 'Our note see theeconomicnode.com'}}]}
    raise AssertionError(url)


class T(unittest.TestCase):
    def test_bluesky(self):
        out = S.src_bluesky(NOW - dt.timedelta(days=3), fake_get, ENV)
        self.assertEqual([i['kind'] for i in out], ['reply', 'mention'])
        self.assertEqual(out[0]['our_note'], 'Our note see theeconomicnode.com')
        self.assertTrue(out[0]['we_linked'])
        self.assertEqual(out[0]['link'], 'https://bsky.app/profile/a.example/post/r1')

    def test_no_login(self):
        with self.assertRaises(S.SkipSource):
            S.src_bluesky(NOW, fake_get, {})

    def test_nostr(self):
        own = 'aa' * 32
        evs = {'n1': {'id': 'n1', 'pubkey': 'bb' * 32, 'created_at': 1766300000, 'kind': 1, 'content': 'reply text', 'tags': [['p', own], ['e', 'o1']]},
               'br': {'id': 'br', 'pubkey': 'cc' * 32, 'created_at': 1766300001, 'kind': 1, 'content': 'bridged', 'tags': [['p', own], ['proxy', 'x', 'atproto']]}}
        def q(filters):
            f = filters[0]
            if '#p' in f: return list(evs.values())
            if 'ids' in f: return [{'id': 'o1', 'pubkey': own, 'content': 'our note'}]
            return [{'pubkey': 'bb' * 32, 'created_at': 1, 'content': json.dumps({'name': 'Bee'})}]
        out = S.src_nostr(NOW - dt.timedelta(days=3), q, own=own)
        self.assertEqual(len(out), 1)
        self.assertEqual((out[0]['kind'], out[0]['our_note'], out[0]['display']), ('reply', 'our note', 'Bee'))

    def test_run_dedupes_and_per_channel_clock(self):
        item = {'id': 'bluesky:1', 'date': '2026-12-21T10:00:00Z'}
        def off(since): raise S.SkipSource('off')
        with tempfile.TemporaryDirectory() as d:
            S.run(d, now=NOW, sources={'bluesky': lambda s: [item], 'x': off})
            st = S.load_state(d)
            self.assertEqual(st['clock'], {'bluesky': '2026-12-21T12:00:00Z'})        # off channel has no clock
            self.assertIn('x', st['skipped'])
            later = NOW + dt.timedelta(days=1)
            seen_since = []
            def bs(since): seen_since.append(since); return [item]
            items, _, _ = S.run(d, now=later, sources={'bluesky': bs, 'x': off})
            self.assertEqual(items, [])
            self.assertEqual(seen_since[0], NOW - dt.timedelta(days=S.OVERLAP_DAYS))   # clock advanced, window does not grow
            self.assertEqual(len(open(os.path.join(d, 'inbox', '2026-12-21.jsonl')).readlines()), 1)

    def test_youtube(self):
        def g(url, params=None, headers=None, body=None):
            if '/channels' in url: return {'items': [{'id': 'UCme'}]}
            if '/commentThreads' in url:
                return {'items': [
                    {'id': 't1', 'snippet': {'totalReplyCount': 0, 'topLevelComment': {'id': 'c1', 'snippet': {'videoId': 'v1', 'authorDisplayName': 'Zed', 'authorChannelId': {'value': 'UCz'}, 'textOriginal': 'Is this real?', 'publishedAt': '2026-12-21T10:00:00Z'}}}},
                    {'id': 't2', 'snippet': {'topLevelComment': {'id': 'c2', 'snippet': {'videoId': 'v1', 'authorChannelId': {'value': 'UCme'}, 'textOriginal': 'ours', 'publishedAt': '2026-12-21T10:00:00Z'}}}}]}
            return {'items': [{'id': 'v1', 'snippet': {'title': 'A video'}}]}
        out = S.src_youtube(NOW - dt.timedelta(days=3), g, {'YOUTUBE_API_KEY': 'k'})
        self.assertEqual([(i['text'], i['our_note']) for i in out], [('Is this real?', 'A video')])
        with self.assertRaises(S.SkipSource):
            S.src_youtube(NOW, g, {})

    def test_x_off_and_on(self):
        with self.assertRaises(S.SkipSource):
            S.src_x(NOW, None, {'X_BEARER_TOKEN': 't'})
        def g(url, params=None, headers=None, body=None):
            if 'by/username' in url: return {'data': {'id': '1'}}
            return {'data': [{'id': '9', 'author_id': '2', 'text': 'hi', 'created_at': '2026-12-21T10:00:00.000Z', 'referenced_tweets': [{'type': 'replied_to', 'id': '8'}]}],
                    'includes': {'users': [{'id': '2', 'username': 'q', 'name': 'Q'}], 'tweets': [{'id': '8', 'author_id': '1', 'text': 'our post'}]}}
        out = S.src_x(NOW, g, {'X_REPLIES_ENABLED': 'true', 'X_BEARER_TOKEN': 't'})
        self.assertEqual((out[0]['kind'], out[0]['our_note']), ('reply', 'our post'))

    def test_manual(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(d + '/manual')
            open(d + '/manual/2026-12-21.jsonl', 'w').write(json.dumps({'platform': 'instagram', 'link': 'https://i/x', 'text': 'cool'}) + '\n')
            out = S.src_manual(d)
            self.assertEqual((out[0]['platform'], out[0]['kind']), ('instagram', 'pasted'))


if __name__ == '__main__':
    unittest.main()
