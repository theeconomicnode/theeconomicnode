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


if __name__ == '__main__':
    unittest.main()
