import unittest, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import platforms as P


class Pin(unittest.TestCase):
    def test_pinners_are_the_platforms_with_a_pin_api(self):
        self.assertEqual(set(P.PINNERS), {'bluesky', 'nostr'})

    def test_nostr_pin_list_event(self):
        sent = []
        P.nostr_keys = lambda: (b'k', 'ab' * 32)
        P.nostr_event = lambda key, pub, kind, content, tags, created_at=None: {'kind': kind, 'tags': tags}
        P.nostr_send = lambda ev: sent.append(ev)
        P.nostr_pin({'id': 'f' * 64})
        self.assertEqual(sent, [{'kind': 10001, 'tags': [['e', 'f' * 64]]}])


    def test_bluesky_pin_fetches_the_cid_and_keeps_profile_fields(self):
        import types
        calls = []

        class R:
            status_code = 200
            def __init__(self, j): self.j = j
            def json(self): return self.j
            def raise_for_status(self): pass

        class S:
            headers = {}
            def post(self, url, **kw):
                calls.append(('post', url, kw.get('json')))
                return R({'accessJwt': 't', 'did': 'did:plc:abc', 'handle': 'h'}) if 'createSession' in url else R({})
            def get(self, url, **kw):
                calls.append(('get', kw['params']))
                if kw['params']['collection'] == 'app.bsky.feed.post':
                    return R({'cid': 'CIDPOST'})
                return R({'cid': 'CIDPROF', 'value': {'$type': 'app.bsky.actor.profile', 'displayName': 'X'}})
        fake = types.SimpleNamespace(Session=S)
        sys.modules['requests'] = fake
        os.environ.update(BLUESKY_HANDLE='h', BLUESKY_APP_PASSWORD='p')
        P._check = lambda r: r
        P.bluesky_pin({'id': 'at://did:plc:abc/app.bsky.feed.post/3kxyz'})
        put = [c for c in calls if c[0] == 'post' and 'putRecord' in c[1]][0][2]
        self.assertEqual(put['record']['pinnedPost'], {'uri': 'at://did:plc:abc/app.bsky.feed.post/3kxyz', 'cid': 'CIDPOST'})
        self.assertEqual(put['record']['displayName'], 'X')
        self.assertEqual(put['swapRecord'], 'CIDPROF')


if __name__ == '__main__':
    unittest.main()
