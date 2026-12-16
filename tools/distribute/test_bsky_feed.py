"""Tests for the Bluesky feed rules (tools/distribute/bsky_feed.py)."""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bsky_feed as F  # noqa: E402

NOW = dt.datetime(2026, 12, 16, 12, 0, tzinfo=dt.timezone.utc)
CFG = F.load_config()


def post(text, uri='at://did:plc:a/app.bsky.feed.post/1', did='did:plc:a', hours=1, likes=3, **rec):
    when = (NOW - dt.timedelta(hours=hours)).strftime('%Y-%m-%dT%H:%M:%SZ')
    return {'uri': uri, 'author': {'did': did}, 'indexedAt': when, 'likeCount': likes,
            'record': dict({'text': text, 'createdAt': when, 'langs': ['en']}, **rec)}


class Rules(unittest.TestCase):
    def setUp(self):
        self.r = F.Rules(CFG)

    def ok(self, p):
        return F.keep(p, self.r)[0]

    def test_economics_post_kept(self):
        self.assertTrue(self.ok(post('New paper on Bitcoin fees and who pays them')))
        self.assertTrue(self.ok(post('Are sats a unit of account yet? The data says no')))

    def test_needs_both_bitcoin_and_economics(self):
        self.assertFalse(self.ok(post('Bitcoin is cool')))
        self.assertFalse(self.ok(post('Inflation data out today')))

    def test_word_matching(self):
        self.assertFalse(self.ok(post('I feel like bitcoin coffee')))       # not "fee"
        self.assertTrue(self.ok(post('bitcoin fees climbed this week')))    # plural matched

    def test_trading_and_altcoins_left_out(self):
        self.assertFalse(self.ok(post('Bitcoin price prediction: the economy says 200k')))
        self.assertFalse(self.ok(post('Bitcoin and ETH payments compared')))
        self.assertFalse(self.ok(post('Bitcoin money giveaway, DM me')))
        self.assertFalse(self.ok(post('Bitcoin leveraged long, money printer go')))

    def test_replies_foreign_language_and_labels_left_out(self):
        self.assertFalse(self.ok(post('Bitcoin fees research', reply={'root': {}})))
        self.assertFalse(self.ok(post('Bitcoin fees research', langs=['de'])))
        p = post('Bitcoin fees research'); p['labels'] = [{'val': 'porn'}]
        self.assertFalse(self.ok(p))

    def test_engagement_floor_except_research_links(self):
        self.assertFalse(self.ok(post('Bitcoin money thoughts', likes=0)))
        self.assertTrue(self.ok(post('Bitcoin money paper https://arxiv.org/abs/1', likes=0)))

    def test_select_ranks_dedupes_and_caps_per_author(self):
        ps = [post('Bitcoin fees study', uri=f'at://x/app.bsky.feed.post/{i}', did='did:plc:same', likes=i) for i in range(5)]
        ps += [post('Bitcoin savings data', uri='at://y/app.bsky.feed.post/1', did='did:plc:other', likes=50)]
        ps += [post('Bitcoin savings data', uri='at://y/app.bsky.feed.post/1', did='did:plc:other', likes=50)]
        ps += [post('Bitcoin economy old', uri='at://z/app.bsky.feed.post/1', did='did:plc:z', hours=200)]
        out = F.select(ps, CFG, NOW)
        self.assertEqual(out[0], 'at://y/app.bsky.feed.post/1')
        self.assertEqual(len(out), 1 + CFG['feed']['per_author'])
        self.assertNotIn('at://z/app.bsky.feed.post/1', out)


if __name__ == '__main__':
    unittest.main()
