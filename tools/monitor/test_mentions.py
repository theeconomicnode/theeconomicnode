"""Tests for mentions.py: what counts as a mention, link detection per source, notability, the private/public split
and that the public side carries counts only. python3 -m unittest discover -s tools/monitor -p 'test_*.py'"""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mentions as M  # noqa: E402

NOW = dt.datetime(2026, 12, 21, 9, 0, tzinfo=dt.timezone.utc)
SINCE = NOW - dt.timedelta(days=8)
TITLES = ['Does anyone price in bitcoin?', 'When bitcoin blocks come slower, fees rise']


class Matching(unittest.TestCase):
    def test_brand_needs_capitals(self):
        self.assertEqual(M.matched('New chart from The Economic Node on fees', TITLES), 'The Economic Node')
        self.assertEqual(M.matched('as the Economic Node found last week', TITLES), 'The Economic Node')
        # the Bitcoin term "economic node" (a node that validates payments) is not us
        self.assertIsNone(M.matched('Run your own economic node; the economic node majority decides', TITLES))

    def test_domain_and_handle(self):
        self.assertEqual(M.matched('see THEECONOMICNODE.com/research', TITLES), 'theeconomicnode')
        self.assertEqual(M.matched('h/t @theeconomicnode', TITLES), 'theeconomicnode')

    def test_study_title(self):
        self.assertTrue(M.matched('Interesting: "When bitcoin blocks come slower, fees rise" (link below)', TITLES)
                        .startswith('title:'))
        self.assertIsNone(M.matched('fees rise when blocks are slow', TITLES))

    def test_queries_quote_titles(self):
        q = M.queries(TITLES)
        self.assertIn('"The Economic Node"', q)
        self.assertIn('"Does anyone price in bitcoin"', q)

    def test_item_scrubs_people(self):
        it = M.item('hn', 'u', NOW, 'By @someone (mail me: a.person@example.org) The Economic Node', 'x', False)
        self.assertNotIn('someone', it['text'])
        self.assertNotIn('example.org', it['text'])


class Sources(unittest.TestCase):
    def test_hn_link_and_kind(self):
        def get(url, params=None, headers=None, as_json=True):
            return {'hits': [
                {'objectID': '1', '_tags': ['story'], 'title': 'The Economic Node: does anyone price in bitcoin?',
                 'url': 'https://theeconomicnode.com/research/x/', 'created_at_i': int(NOW.timestamp()), 'points': 3},
                {'objectID': '2', '_tags': ['comment'], 'comment_text': 'The Economic Node says fees rise',
                 'created_at_i': int(NOW.timestamp())},
                {'objectID': '3', '_tags': ['comment'], 'comment_text': 'an economic node is any full node',
                 'created_at_i': int(NOW.timestamp())}]}
        rows = {r['url'][-1]: r for r in M.src_hn(SINCE, NOW, TITLES, get)}
        self.assertEqual(set(rows), {'1', '2'})
        self.assertTrue(rows['1']['linked'])
        self.assertFalse(rows['2']['linked'])
        self.assertEqual(rows['1']['kind'], 'story')
        self.assertTrue(M.notable(rows['1']))            # any HN story about us is notable
        self.assertFalse(M.notable(rows['2']))

    def test_news_confirms_on_the_page(self):
        pages = {
            'https://news.example/a': b'<p>Data from The Economic Node shows...</p>',
            'https://news.example/b': b'<p>Per <a href="https://theeconomicnode.com/research/x/">The Economic Node</a></p>',
            'https://news.example/c': b'<p>the economic node of the region</p>'}

        def get(url, params=None, headers=None, as_json=True):
            if 'gdeltproject' in url:
                return json.dumps({'articles': [{'url': u, 'title': 't', 'seendate': '20261219T101500Z',
                                                 'domain': 'news.example'} for u in pages]}).encode()
            return pages[url]
        rows = {r['url'][-1]: r for r in M.src_news(SINCE, NOW, TITLES[:0], get, pause=0)}
        self.assertEqual(set(rows), {'a', 'b'})          # c is a case-insensitive false match
        self.assertFalse(rows['a']['linked'])
        self.assertTrue(rows['b']['linked'])
        self.assertTrue(M.notable(rows['a']))

    def test_news_without_json_is_an_error(self):
        get = lambda url, params=None, headers=None, as_json=True: b'Please limit requests'
        with self.assertRaises(RuntimeError):
            M.src_news(SINCE, NOW, [], get, pause=0)

    def test_nostr_skips_own_and_unrelated(self):
        own = M.own_nostr_pubkey()
        evs = [{'id': 'e1', 'pubkey': 'aa', 'kind': 1, 'created_at': int(NOW.timestamp()),
                'content': 'The Economic Node chart on fees'},
               {'id': 'e2', 'pubkey': own or 'self', 'kind': 1, 'created_at': int(NOW.timestamp()),
                'content': 'New from The Economic Node: theeconomicnode.com'},
               {'id': 'e3', 'pubkey': 'bb', 'kind': 1, 'created_at': int(NOW.timestamp()), 'content': 'gm'}]
        rows = M.src_nostr(SINCE, NOW, TITLES, query=lambda f: evs, own_ids_lookup=False)
        ids = {r['url'].rsplit('/', 1)[1] for r in rows}
        self.assertIn('e1', ids)
        self.assertNotIn('e3', ids)
        if own:
            self.assertNotIn('e2', ids)

    def test_own_nostr_key_is_found(self):
        self.assertEqual(len(M.own_nostr_pubkey()), 64)   # our own notes must be recognised and left out

    def test_nostr_bridged_copy_of_our_post_is_skipped(self):
        ev = {'id': 'e9', 'pubkey': 'cc', 'kind': 1, 'created_at': int(NOW.timestamp()),
              'content': 'The Economic Node: new study theeconomicnode.com/research/x/',
              'tags': [['proxy', 'at://did:plc:ours/app.bsky.feed.post/abc', 'atproto']]}
        self.assertTrue(M.bridged_from_us(ev, ['theeconomicnode', 'did:plc:ours']))
        self.assertFalse(M.bridged_from_us(ev, ['theeconomicnode', 'did:plc:other']))
        self.assertFalse(M.bridged_from_us(ev, ['theeconomicnode', '']))

    def test_gdelt_phrase_drops_punctuation(self):
        self.assertEqual(M.gdelt_phrase('"When bitcoin blocks come slower, fees rise"'),
                         '"When bitcoin blocks come slower fees rise"')
        self.assertEqual(M.gdelt_phrase('theeconomicnode'), 'theeconomicnode')

    def test_news_one_failed_query_is_not_fatal(self):
        calls = []

        def get(url, params=None, headers=None, as_json=True):
            calls.append(params and params.get('query'))
            if params and params['query'] == 'theeconomicnode':
                raise OSError('429')
            return b'{}'
        self.assertEqual(M.src_news(SINCE, NOW, [], get, pause=0), [])

    def test_bluesky_skipped_without_login(self):
        old = os.environ.pop('BLUESKY_APP_PASSWORD', None)
        try:
            with self.assertRaises(M.SkipSource):
                M.src_bluesky(SINCE, NOW, TITLES)
        finally:
            if old is not None:
                os.environ['BLUESKY_APP_PASSWORD'] = old

    def test_social_notability(self):
        it = {'source': 'bluesky', 'kind': 'post', 'signals': {'likes': 20, 'reposts': 5}, 'term': 'x'}
        self.assertTrue(M.notable(it))
        it['signals'] = {'likes': 3, 'reposts': 1}
        self.assertFalse(M.notable(it))


class Run(unittest.TestCase):
    def fake(self, rows):
        return {'hn': lambda s, n, t: rows, 'broken': lambda s, n, t: 1 / 0,
                'skipme': lambda s, n, t: (_ for _ in ()).throw(M.SkipSource('no key'))}

    def test_private_store_public_counts_and_dedupe(self):
        rows = [M.item('hn', 'https://news.ycombinator.com/item?id=9', NOW, 'The Economic Node, said @someone',
                       'The Economic Node', False, {'points': 40}, 'comment')]
        with tempfile.TemporaryDirectory() as d:
            store, pub = os.path.join(d, 'private'), os.path.join(d, 'public')
            s, new = M.run(store, pub, now=NOW, sources=self.fake(rows), titles=TITLES)
            self.assertEqual((s['new'], s['unlinked'], s['notable']), (1, 1, 1))
            self.assertEqual(s['sources']['broken'], {'error': 'ZeroDivisionError'})
            self.assertEqual(s['sources']['skipme'], {'skipped': 'no key'})
            self.assertIn('item?id=9', M.read_text(os.path.join(store, 'reports', '2026-12-21.md')))
            public = ''.join(M.read_text(os.path.join(pub, f)) for f in os.listdir(pub))
            self.assertNotIn('ycombinator', public)       # public side: counts only
            self.assertNotIn('someone', public)
            self.assertIn('1 Hacker News item(s)', M.read_text(os.path.join(pub, 'notable.txt')))
            # next week: the same item is not new, and the notable note is removed
            s2, _ = M.run(store, pub, now=NOW + dt.timedelta(days=7), sources=self.fake(rows), titles=TITLES)
            self.assertEqual(s2['new'], 0)
            self.assertFalse(os.path.exists(os.path.join(pub, 'notable.txt')))

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            M.run(os.path.join(d, 's'), os.path.join(d, 'p'), now=NOW, dry_run=True, sources={}, titles=TITLES)
            self.assertEqual(os.listdir(d), [])

    def test_first_run_looks_back_further(self):
        with tempfile.TemporaryDirectory() as d:
            s, _ = M.run(d, now=NOW, dry_run=True, sources={}, titles=TITLES)
            self.assertEqual(s['since'], (NOW - dt.timedelta(days=M.FIRST_RUN_DAYS)).strftime('%Y-%m-%d'))


class Monthly(unittest.TestCase):
    def test_impact_sums_the_month(self):
        import impact
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'monitor', 'mentions'))
            for day, n in (('2027-01-04', 2), ('2027-01-11', 1), ('2026-12-28', 9)):
                M.write(os.path.join(d, 'monitor', 'mentions', f'{day}.json'), json.dumps(
                    {'new': n, 'unlinked': n, 'notable': 0, 'sources': {'hn': {'new': n, 'unlinked': n, 'linked': 0, 'unknown': 0},
                                                                       'bluesky': {'skipped': 'no login'}}}))
            text = '\n'.join(impact.mentions_month(d, '2027-01-01', '2027-01-31'))
            self.assertIn('2 weekly run(s); 3 new mention(s), 3 without a link', text)
            self.assertIn('bluesky: new 0, unlinked 0, linked 0, unknown 0, failed runs 2', text)
            self.assertIn('No weekly', '\n'.join(impact.mentions_month(d, '2027-03-01', '2027-03-31')))


if __name__ == '__main__':
    unittest.main()
