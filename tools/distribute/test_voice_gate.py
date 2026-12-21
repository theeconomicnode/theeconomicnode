import datetime as dt, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check, postqueue as q


def post(text, when=dt.datetime(2026, 12, 25, tzinfo=dt.timezone.utc), kind='study', **extra):
    return q.Post('/tmp/x/post.toml', {'id': 'p', 'kind': kind, 'scheduled': when, 'platforms': ['bluesky'],
                                       'parts': [{'text': text}], **extra})


class VoiceGate(unittest.TestCase):
    def test_costly_phrases_and_sats(self):
        self.assertEqual(check.voice_trips(post('A shop bill of $100 sat on a round figure.')), [])
        self.assertIn('an amount in sats', check.voice_trips(post('Coins of 1,000 sats or more moved.')))
        self.assertIn('beyond chance', check.voice_trips(post('Round in dollars beyond chance.')))

    def test_cutoff_only_for_the_check(self):
        old = post('Round in dollars beyond chance.', when=dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc))
        self.assertEqual(check.voice_trips(old), [])
        self.assertTrue(check.voice_trips(old, always=True))

    def test_media_mismatch_fails_closed_on_a_strange_source(self):
        self.assertEqual(check.media_mismatch(post('t')), '')
        self.assertTrue(check.media_mismatch(post('t', kind='video', source='https://example.com/x')))
        self.assertEqual(check.media_mismatch(post('t', kind='video')), '')


if __name__ == '__main__':
    unittest.main()
