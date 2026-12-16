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
        self.assertTrue(self.ok(post('Are sats a unit of account yet? The evidence says no')))

    def test_needs_both_bitcoin_and_economics(self):
        self.assertFalse(self.ok(post('Bitcoin is cool')))
        self.assertFalse(self.ok(post('Inflation data out today')))

    def test_word_matching(self):
        self.assertFalse(self.ok(post('bitcoin feeds are hard to read')))            # "fee rate" is not "feeds"
        self.assertTrue(self.ok(post('bitcoin transaction fees climbed this week')))   # plural matched
        self.assertTrue(self.ok(post('bitcoin fee rates rose')))

    def test_trading_and_altcoins_left_out(self):
        self.assertFalse(self.ok(post('Bitcoin price prediction: the economy says 200k')))
        self.assertFalse(self.ok(post('Bitcoin and ETH economics compared')))
        self.assertFalse(self.ok(post('Bitcoin economics giveaway, DM me')))
        self.assertFalse(self.ok(post('Bitcoin leveraged long, sound money go')))

    def test_replies_foreign_language_and_labels_left_out(self):
        self.assertFalse(self.ok(post('Bitcoin fee market research', reply={'root': {}})))
        self.assertFalse(self.ok(post('Bitcoin fee market research', langs=['de'])))
        p = post('Bitcoin fee market research'); p['labels'] = [{'val': 'porn'}]
        self.assertFalse(self.ok(p))

    def test_engagement_floor_except_research_links(self):
        self.assertFalse(self.ok(post('Bitcoin economics thoughts', likes=1)))
        self.assertTrue(self.ok(post('Bitcoin economics paper https://arxiv.org/abs/1', likes=0)))

    def test_price_news_and_promotion_left_out(self):
        self.assertFalse(self.ok(post('Bitcoin slides toward $45,000 as monetary policy bites')))
        self.assertFalse(self.ok(post('Bitcoin economics #a #b #c #d')))
        self.assertFalse(self.ok(post('Why bitcoin lost half, a study https://x.blogspot.com/p')))
        self.assertFalse(self.ok(post('Inflation data: a study', likes=9)))   # Bitcoin must be in the post's own text

    def test_select_ranks_dedupes_and_caps_per_author(self):
        ps = [post('Bitcoin fee market study', uri=f'at://x/app.bsky.feed.post/{i}', did='did:plc:same', likes=i) for i in range(5)]
        ps += [post('Bitcoin savings evidence', uri='at://y/app.bsky.feed.post/1', did='did:plc:other', likes=50)]
        ps += [post('Bitcoin savings evidence', uri='at://y/app.bsky.feed.post/1', did='did:plc:other', likes=50)]
        ps += [post('Bitcoin economy old study', uri='at://z/app.bsky.feed.post/1', did='did:plc:z', hours=200)]
        out = F.select(ps, CFG, NOW)
        self.assertEqual(out[0], 'at://y/app.bsky.feed.post/1')
        self.assertEqual(len(out), 1 + CFG['feed']['per_author'])
        self.assertNotIn('at://z/app.bsky.feed.post/1', out)


if __name__ == '__main__':
    unittest.main()
