"""Offline tests for the research-question collector (no network)."""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import collect as C

NOW = dt.datetime(2026, 12, 13, 22, 0, tzinfo=dt.timezone.utc)


class Reader(unittest.TestCase):
    def test_form_sections(self):
        b = '### Which study prompted it (optional)\n\ndoes-anyone-price-in-bitcoin\n\n### Your question\n\nDo merchants mail @bob@example.com rounded totals\n\n### Why it matters (optional)\n\n_No response_'
        sec = C.form_sections(b)
        self.assertEqual(sec['which study prompted it (optional)'], 'does-anyone-price-in-bitcoin')
        self.assertNotIn('why it matters (optional)', sec)
        self.assertNotIn('bob@', C.scrub(sec['your question']))


class Text(unittest.TestCase):
    def test_scrub_removes_people(self):
        s = C.scrub('Thanks @alice_b! Mail bob@example.com or see nostr:npub1' + 'q' * 58
                    + ' and https://bsky.app/profile/carol.bsky.social for more')
        for bad in ('alice', 'bob@', 'npub1', 'carol'):
            self.assertNotIn(bad, s)

    def test_scrub_drops_quoted_reply(self):
        self.assertNotIn('Dave', C.scrub('Point.\nOn Mon, Dave Smith wrote:\n> old text\nNew?'))

    def test_questions_in_keeps_economic_questions_only(self):
        text = ('I have been thinking. Do higher fees push small payments off the chain entirely? '
                'What colour is the logo on the new website? Should I buy bitcoin now before the halving?')
        self.assertEqual(C.questions_in(text), ['Do higher fees push small payments off the chain entirely?'])

    def test_relevant_needs_bitcoin_context_on_general_sources(self):
        self.assertFalse(C.relevant('hn', 'Why do bank fees rise?', ''))
        self.assertTrue(C.relevant('hn', 'Why do bitcoin fees rise?', ''))
        self.assertTrue(C.relevant('stackexchange', 'Why do fees rise in a mempool backlog?', ''))

    def test_noise_titles_dropped(self):
        self.assertIsNone(C.make_item('stackexchange', 'u', NOW, 'Will BTC hit 200k? Price prediction', '', {}, True))

    def test_bot_and_affiliate_noise(self):
        self.assertEqual(C.questions_in('Bitcoin collateral loans are up. Sentiment: neutral. Trading this money flow?'), [])

    def test_make_item_title_question(self):
        it = C.make_item('stackexchange', 'https://bitcoin.stackexchange.com/q/1', NOW,
                         'How much of the UTXO set is dust at current fee rates', '<p>Body text.</p>', {'score': 3}, True)
        self.assertEqual(it['questions'][0], 'How much of the UTXO set is dust at current fee rates')
        self.assertEqual(it['date'], '2026-12-13')
        self.assertIn('dust', it['econ_terms'])


class Feeds(unittest.TestCase):
    def test_atom_and_rss(self):
        atom = b'''<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Re: Fee market</title>
        <link href="https://example.org/m/1"/><updated>2026-12-12T10:00:00Z</updated>
        <content type="html">Is the fee market enough to pay for security after the subsidy ends?</content></entry></feed>'''
        rows = C.atom_or_rss(atom)
        self.assertEqual(rows[0][1], 'https://example.org/m/1')
        rss = b'''<rss><channel><item><title>Savings</title><link>https://example.org/t/2</link>
        <pubDate>Sat, 12 Dec 2026 10:00:00 +0000</pubDate><description>x</description></item></channel></rss>'''
        self.assertEqual(C.atom_or_rss(rss)[0][2].day, 12)


class Run(unittest.TestCase):
    def setUp(self):
        self.saved = dict(C.SOURCES)
        self.saved_news = C.news
        C.news = lambda store, now, dry_run=False, days=C.DEFAULT_DAYS: ([], {})     # offline

    def tearDown(self):
        C.SOURCES.clear()
        C.SOURCES.update(self.saved)
        C.news = self.saved_news

    def test_run_writes_new_items_and_state_and_dedupes(self):
        calls = []

        def fake(since, now):
            calls.append((now - since).days)
            return [C.make_item('stackexchange', 'https://e/q/1', NOW, 'Do fees rise with the mempool backlog', '', {}, True)]

        def broken(since, now):
            raise RuntimeError('down')

        C.SOURCES.clear()
        C.SOURCES.update({'stackexchange': fake, 'hn': broken})
        with tempfile.TemporaryDirectory() as d:
            s, items = C.run(d, now=NOW)
            self.assertEqual(calls, [C.FIRST_RUN_DAYS])
            self.assertEqual((s['stackexchange']['kept'], s['hn']['status']), (1, 'failed'))
            s, items = C.run(d, now=NOW + dt.timedelta(days=7))
            self.assertEqual(calls[-1], C.DEFAULT_DAYS)
            self.assertEqual(items, [])                       # same id already stored
            with open(os.path.join(d, 'raw', '2026-12-13.jsonl')) as f:
                self.assertEqual(len(f.readlines()), 1)
            with open(os.path.join(d, 'state.json')) as f:
                self.assertIn('last_ok', json.load(f)['sources']['stackexchange'])

    def test_concepts_due_order(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'concepts.jsonl'), 'w') as f:
                for c in ({'id': 'C-1', 'concept': 'a', 'status': 'indexed', 'priority': 5},
                          {'id': 'C-2', 'concept': 'b', 'status': 'indexed', 'priority': 1},
                          {'id': 'C-3', 'concept': 'c', 'status': 'covered', 'priority': 1}):
                    f.write(json.dumps(c) + '\n')
            due = C.concepts_due(d, {'literature': {'C-2': '2026-12-01'}}, 5)
            self.assertEqual([c['id'] for c in due], ['C-1', 'C-2'])

    def test_literature_saves_leads_once(self):
        saved = (C.arxiv_search, C.crossref_search)
        C.arxiv_search = lambda t: [{'title': 'T', 'year': '2025', 'venue': 'arXiv', 'url': 'https://arxiv.org/abs/1', 'authors': []}]
        C.crossref_search = lambda t: []
        C.time.sleep, sleep = (lambda s: None), C.time.sleep
        try:
            with tempfile.TemporaryDirectory() as d:
                with open(os.path.join(d, 'concepts.jsonl'), 'w') as f:
                    f.write(json.dumps({'id': 'C-1', 'concept': 'house money', 'synonyms': ['wealth effect'],
                                        'status': 'indexed'}) + '\n')
                state = {}
                self.assertEqual(len(C.literature(d, state, NOW)), 1)
                self.assertEqual(len(C.literature(d, state, NOW)), 0)
                self.assertEqual(state['literature']['C-1'], '2026-12-13')
        finally:
            C.arxiv_search, C.crossref_search = saved
            C.time.sleep = sleep

    def test_news_keeps_testable_subjects_once(self):
        rss = b'''<rss><channel>
        <item><title>Fed cuts interest rates</title><link>https://n/1</link><pubDate>Sat, 12 Dec 2026 10:00:00 +0000</pubDate><description>x</description></item>
        <item><title>Celebrity wedding</title><link>https://n/2</link><pubDate>Sat, 12 Dec 2026 10:00:00 +0000</pubDate><description>y</description></item>
        <item><title>Old bitcoin story</title><link>https://n/3</link><pubDate>Sat, 01 Nov 2026 10:00:00 +0000</pubDate><description>z</description></item>
        </channel></rss>'''
        saved_get, saved_feeds = C.get, dict(C.NEWS_FEEDS)
        C.get = lambda url, params=None, headers=None, as_json=True: rss
        C.NEWS_FEEDS.clear()
        C.NEWS_FEEDS['t'] = 'https://feed'
        try:
            with tempfile.TemporaryDirectory() as d:
                rows, st = self.saved_news(d, NOW)
                self.assertEqual([r['url'] for r in rows], ['https://n/1'])
                self.assertEqual(self.saved_news(d, NOW)[0], [])
        finally:
            C.get = saved_get
            C.NEWS_FEEDS.clear()
            C.NEWS_FEEDS.update(saved_feeds)

    def test_markets_keeps_topic_titles_once_without_odds(self):
        def fake_get(url, params=None, headers=None, as_json=True):
            if 'polymarket' in url:
                return {'events': [{'slug': 'q', 'title': 'Quantum breaks Bitcoin by ___?', 'volume': 191558.4},
                                   {'slug': 'x', 'title': 'Who wins the Super Bowl?', 'volume': 9}]}
            return {'events': [{'event_ticker': 'KXRSA', 'title': 'Will the RSA-2048 challenge number be factored?',
                                'category': 'Science and Technology'}], 'cursor': ''}
        old, old_sleep, old_topics = C.get, C.time.sleep, C.MARKET_TOPICS
        C.get, C.time.sleep, C.MARKET_TOPICS = fake_get, lambda s: None, ['quantum']
        try:
            with tempfile.TemporaryDirectory() as d:
                rows, st = C.markets(d, NOW)
                self.assertEqual(sorted(r['platform'] for r in rows), ['kalshi', 'polymarket'])
                self.assertTrue(all('odds' not in r and 'price' not in r for r in rows))
                rows2, _ = C.markets(d, NOW)
                self.assertEqual(rows2, [])
        finally:
            C.get, C.time.sleep, C.MARKET_TOPICS = old, old_sleep, old_topics

    def test_dry_run_writes_nothing(self):
        C.SOURCES.clear()
        C.SOURCES.update({'x': lambda s, n: []})
        with tempfile.TemporaryDirectory() as d:
            C.run(d, dry_run=True, now=NOW)
            self.assertEqual(os.listdir(d), [])


if __name__ == '__main__':
    unittest.main()
