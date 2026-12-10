import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import communities as C


class P:
    def __init__(self, kind):
        self.kind, self.labels = kind, {}


CFG = {'enabled': True, 'bluesky': {'tag': [{'tag': 'EconSky', 'kinds': ['study']}]}, 'nostr': {'topics': ['bitcoin', 'economics']}}


class Communities(unittest.TestCase):
    def test_tag_added_with_facet(self):
        text, f = C.bluesky_tag(P('study'), 'Small amounts are now round in dollars. https://x.org/a', CFG)
        self.assertTrue(text.endswith('\n\n#EconSky'))
        b = text.encode()
        self.assertEqual(b[f[0]['index']['byteStart']:f[0]['index']['byteEnd']], b'#EconSky')
        self.assertEqual(f[0]['features'][0], {'$type': 'app.bsky.richtext.facet#tag', 'tag': 'EconSky'})

    def test_facet_offsets_count_bytes(self):
        text, f = C.bluesky_tag(P('study'), 'Prices in € and ₿ differ', CFG)
        b = text.encode()
        self.assertEqual(b[f[0]['index']['byteStart']:f[0]['index']['byteEnd']], b'#EconSky')

    def test_skipped_when_too_long_wrong_kind_or_present(self):
        long = 'x' * 295
        self.assertEqual(C.bluesky_tag(P('study'), long, CFG), (long, []))
        self.assertEqual(C.bluesky_tag(P('test'), 'hi', CFG), ('hi', []))
        self.assertEqual(C.bluesky_tag(P('study'), 'hi #econsky', CFG), ('hi #econsky', []))

    def test_off_switch(self):
        os.environ['COMMUNITY_TAGS'] = 'false'
        try:
            self.assertEqual(C.config(), {})
        finally:
            del os.environ['COMMUNITY_TAGS']
        self.assertTrue(C.config().get('enabled'))

    def test_nostr_topics(self):
        self.assertEqual(C.nostr_topics(P('study'), CFG), [['t', 'bitcoin'], ['t', 'economics']])


if __name__ == '__main__':
    unittest.main()
