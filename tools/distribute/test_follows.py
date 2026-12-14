"""Tests for follows.py: python3 -m unittest discover -s tools/distribute -p 'test_*.py'"""
import contextlib, datetime as dt, io, json, os, random, re, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import follows as F

NOW = dt.datetime(2026, 12, 11, 15, 5, tzinfo=dt.timezone.utc)
HERE = os.path.dirname(os.path.abspath(__file__))


def cfg(**kw):
    c = F.load_config()
    c.update(kw)
    return c


def cand(i, signal='topic', **kw):
    c = {'platform': 'bluesky', 'id': f'did:plc:person{i}', 'handle': f'person{i}.bsky.social', 'name': f'Person {i}',
         'url': f'https://bsky.app/profile/person{i}.bsky.social', 'signal': signal, 'query': 'bitcoin fees',
         'study': '*', 'post_url': f'https://bsky.app/profile/person{i}.bsky.social/post/abc{i}',
         'excerpt': f'New data on bitcoin fees and who pays them, part {i}', 'post_time': NOW - dt.timedelta(days=1),
         'bio': 'Economist working on payments data', 'followers': 900, 'follows': 300, 'labels': [], 'following': False}
    c.update(kw)
    return c


class FakeClient:
    def __init__(self, cands, fail=None):
        self.cands, self.fail, self.followed, self.unfollowed = cands, fail, [], []
        self.self_ids = {'did:plc:us'}

    def discover(self, queries, since, seeds=(), cfg=None, rng=None):
        self.seeds = list(seeds)
        return list(self.cands)

    def already(self):
        return set()

    def follow(self, c):
        if self.fail:
            raise self.fail
        self.followed.append(c['id'])
        return {'record': f'at://did:plc:us/app.bsky.graph.follow/{len(self.followed)}'}

    def unfollow_vetoed(self, entry):
        self.unfollowed.append(entry['account']['id'])
        return {}


def quiet(fn, *a, **kw):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = fn(*a, **kw)
    return r, buf.getvalue()


class Config(unittest.TestCase):
    def test_hard_cap_wins(self):
        with tempfile.NamedTemporaryFile('w', suffix='.toml', delete=False) as f:
            f.write('enabled = true\ndaily_cap = 500\nper_run_max = 50\n')
        try:
            c = F.load_config(f.name)
        finally:
            os.remove(f.name)
        self.assertEqual(c['daily_cap'], 20)
        self.assertLessEqual(c['per_run_max'], 20)

    def test_switches(self):
        c = cfg(enabled=True)
        self.assertTrue(F.switched_on(c, {'DISTRIBUTION_ENABLED': 'true'})[0])
        self.assertFalse(F.switched_on(c, {'DISTRIBUTION_ENABLED': 'true', 'FOLLOWS_ENABLED': 'false'})[0])
        self.assertFalse(F.switched_on(c, {})[0])
        self.assertFalse(F.switched_on(cfg(enabled=False), {'DISTRIBUTION_ENABLED': 'true'})[0])

    def test_cron_matches_hours(self):
        wf = open(os.path.join(F.q.ROOT, '.github', 'workflows', 'distribution-follows.yml'), encoding='utf-8').read()
        m = re.search(r"cron: '(\d+) ([\d,\-]+) \* \* \*'", wf)
        hours = set()
        for part in m.group(2).split(','):
            a, _, b = part.partition('-')
            hours.update(range(int(a), int(b or a) + 1))
        self.assertEqual(hours, set(cfg()['run_hours_utc']))

    def test_unpublished_study_queries_unused(self):
        c = cfg(topics=[{'study': '*', 'queries': ['a']}, {'study': 'later', 'queries': ['b']}])
        self.assertEqual([x for x, _ in F.active_queries(c, set())], ['a'])
        self.assertEqual(len(F.active_queries(c, {'later'})), 2)

    def test_config_names_no_accounts(self):
        text = open(F.CONFIG).read()
        self.assertNotRegex(text, r'@\w|bsky\.social|npub1|did:plc')


class Quota(unittest.TestCase):
    def test_never_over_cap_over_a_day(self):
        c = cfg()
        for seed in range(30):
            rng, done = random.Random(seed), 0
            for h in range(24):
                done += F.run_quota(c, done, NOW.replace(hour=h), rng)
            self.assertLessEqual(done, 20)
            self.assertGreaterEqual(done, 14)    # spread, but close to the cap when candidates exist

    def test_outside_window_and_cap(self):
        c = cfg()
        self.assertEqual(F.run_quota(c, 0, NOW.replace(hour=6), random.Random(1)), 0)
        self.assertEqual(F.run_quota(c, 20, NOW.replace(hour=15), random.Random(1)), 0)
        self.assertLessEqual(F.run_quota(c, 0, NOW.replace(hour=23), random.Random(1)), c['per_run_max'])


class Eligibility(unittest.TestCase):
    def ok(self, c, veto=frozenset(), ever=frozenset(), already=frozenset()):
        return F.eligible(c, cfg(), veto, ever, already, {'did:plc:us'}, NOW)

    def test_good_topic_candidate(self):
        self.assertEqual(self.ok(cand(1)), (True, ''))

    def test_topic_needs_professional_profile(self):
        self.assertFalse(self.ok(cand(1, bio='Just vibes'))[0])

    def test_cited_needs_no_professional_profile(self):
        self.assertTrue(self.ok(cand(1, 'cited', bio='Just vibes', excerpt='nice chart'))[0])

    def test_spam_screen(self):
        self.assertFalse(self.ok(cand(1, bio='Economist. Giveaway every week, DM me'))[0])
        self.assertFalse(self.ok(cand(1, 'cited', name='100x signals'))[0])

    def test_follow_farm_and_small(self):
        self.assertFalse(self.ok(cand(1, followers=300, follows=5000))[0])
        self.assertFalse(self.ok(cand(1, followers=10))[0])
        self.assertTrue(self.ok(cand(1, followers=None, follows=None))[0])    # Nostr: no counts

    def test_old_post_off_topic_labels(self):
        self.assertFalse(self.ok(cand(1, post_time=NOW - dt.timedelta(days=40)))[0])
        self.assertFalse(self.ok(cand(1, excerpt='Inflation data for the euro area'))[0])
        self.assertFalse(self.ok(cand(1, labels=['spam']))[0])

    def test_price_talk_and_spam_posts_screened(self):
        self.assertFalse(self.ok(cand(1, excerpt='Bitcoin is back above $47,000 while the AI trade is cracking'))[0])
        self.assertFalse(self.ok(cand(1, excerpt='Live SOL airdrop! Claim your bitcoin allocation'))[0])
        self.assertFalse(self.ok(cand(1, bio='Crypto realtor, writer and developer'))[0])
        self.assertTrue(self.ok(cand(1, excerpt='Bitcoin is not a store of value, the data shows'))[0])

    def test_general_bitcoiner_needs_clearly_economic_post(self):
        self.assertTrue(self.ok(cand(1, bio='Bitcoiner, dad, hiker', excerpt='Bitcoin fees are a tax on small payments'))[0])
        self.assertFalse(self.ok(cand(1, bio='Bitcoiner, dad, hiker', excerpt='Bitcoin fees are high today'))[0])

    def test_news_feeds_bots_and_launches_screened(self):
        self.assertFalse(self.ok(cand(1, handle='worldnewsbriefly.bsky.social'))[0])
        self.assertFalse(self.ok(cand(1, name='Satoshi Quotes'))[0])
        self.assertFalse(self.ok(cand(1, excerpt='Bitcoin Market Update. Price: $47,659 24h Change: -0.06%, fees 2 sat/vB'))[0])
        self.assertFalse(self.ok(cand(1, excerpt='Our wallet is now live! Spending bitcoin made easy, low fees'))[0])
        self.assertTrue(self.ok(cand(1, bio='Economics reporter, news desk'))[0])

    def test_same_post_from_two_accounts_skipped(self):
        same = 'Merchants in Amsterdam accept bitcoin payments over Lightning'
        picked, reasons, _ = F.choose([cand(1, excerpt=same), cand(2, excerpt=same), cand(3)], cfg(), set(), set(),
                                      set(), set(), NOW, 5)
        self.assertEqual([c['id'] for c in picked], ['did:plc:person3'])
        self.assertEqual(reasons.get('same post as another account'), 2)

    def test_never_refollow_veto_self_already(self):
        c = cand(1)
        self.assertFalse(self.ok(c, ever={c['id']})[0])
        self.assertFalse(self.ok(c, already={c['id']})[0])
        self.assertFalse(self.ok(cand(1, following=True))[0])
        self.assertFalse(self.ok(c, veto={('bluesky', 'person1.bsky.social')})[0])
        self.assertFalse(self.ok(c, veto={('*', 'did:plc:person1')})[0])
        self.assertTrue(self.ok(c, veto={('nostr', 'person1.bsky.social')})[0])
        self.assertFalse(self.ok(cand(1, id='did:plc:us'))[0])

    def test_choose_prefers_cited_one_per_account(self):
        cs = [cand(1), cand(1, 'cited'), cand(2), cand(3, bio='nothing')]
        chosen, reasons, pool = F.choose(cs, cfg(), set(), set(), set(), {'did:plc:us'}, NOW, 5)
        self.assertEqual([c['id'] for c in chosen][0], 'did:plc:person1')
        self.assertEqual(chosen[0]['signal'], 'cited')
        self.assertEqual(len(pool), 2)
        self.assertEqual(sum(reasons.values()), 1)


class Veto(unittest.TestCase):
    def test_parse(self):
        from platforms import bech32_encode
        pk = '11' * 32
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'veto.txt')
            with open(p, 'w') as f:
                f.write(f'# comment\nbluesky @Someone.bsky.social\nnostr {bech32_encode("npub", bytes.fromhex(pk))}\n'
                        'did:plc:abc  # all platforms\n\n')
            v = F.load_veto(p)
        self.assertEqual(v, {('bluesky', 'someone.bsky.social'), ('nostr', pk), ('*', 'did:plc:abc')})


class NostrContacts(unittest.TestCase):
    def test_add_keeps_everything(self):
        cur = {'created_at': 5, 'tags': [['p', 'a' * 64], ['p', 'b' * 64, 'wss://r', 'x']], 'content': '{"r":1}'}
        tags, content = F.contacts_plus(cur, 'c' * 64)
        self.assertEqual(tags[:2], cur['tags'])
        self.assertEqual(tags[2], ['p', 'c' * 64])
        self.assertEqual(content, '{"r":1}')
        self.assertIsNone(F.contacts_plus(cur, 'a' * 64))

    def test_remove_only_one(self):
        cur = {'created_at': 5, 'tags': [['p', 'a' * 64], ['p', 'b' * 64]], 'content': ''}
        self.assertEqual(F.contacts_minus(cur, 'a' * 64)[0], [['p', 'b' * 64]])
        self.assertIsNone(F.contacts_minus(cur, 'c' * 64))

    def test_newest_wins_over_a_relay_that_lost_it(self):
        stored = {'kind': 3, 'created_at': 100, 'tags': [['p', 'a' * 64]]}
        older = {'kind': 3, 'created_at': 50, 'tags': []}
        self.assertIs(F.newest_contacts([older], stored), stored)
        self.assertIsNone(F.newest_contacts([], None))

    def test_verify_event(self):
        from coincurve import PrivateKey
        import platforms as P
        k = PrivateKey()
        pub = k.public_key_xonly.format().hex()
        ev = P.nostr_event(k, pub, 1, 'hello', [])
        self.assertTrue(F.verify_event(ev))
        self.assertFalse(F.verify_event(dict(ev, content='forged')))


class Runs(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.store = F.Store(self.d)
        self.slept = []

    def go(self, clients, dry=False, now=NOW, seed=3, veto=frozenset()):
        c = cfg(per_run_max=3)
        return quiet(F.run, c, self.store, set(veto), {'does-anyone-price-in-bitcoin'}, now=now, rng=random.Random(seed),
                     sleep=self.slept.append, dry=dry, clients=clients)

    def test_follows_log_and_public_output_has_counts_only(self):
        fake = FakeClient([cand(i) for i in range(10)])
        (failed, out) = self.go({'bluesky': fake, 'nostr': FakeClient([])}, now=NOW.replace(hour=23))
        self.assertEqual(failed, 0)
        self.assertTrue(1 <= len(fake.followed) <= 3)
        self.assertEqual(len(self.store.entries), len(fake.followed))
        e = self.store.entries[0]
        self.assertEqual(e['action'], 'follow')
        self.assertTrue(e['why']['post_url'].startswith('https://bsky.app/'))
        self.assertNotIn('person', out)                     # no handle or id in the public log
        self.assertNotIn('did:plc', out)
        report = open(os.path.join(self.d, 'FOLLOWS.md'), encoding='utf-8').read()
        self.assertIn(e['account']['handle'], report)
        self.assertEqual(len(F.Store(self.d).entries), len(fake.followed))   # persisted

    def test_dry_run_follows_nobody(self):
        fake = FakeClient([cand(i) for i in range(10)])
        failed, out = self.go({'bluesky': fake, 'nostr': FakeClient([])}, dry=True, now=NOW.replace(hour=23))
        self.assertEqual(fake.followed, [])
        self.assertEqual(self.store.entries, [])
        self.assertIn('dry run', out)

    def test_daily_cap_across_runs(self):
        fake = FakeClient([cand(i) for i in range(200)])
        for h in list(range(11, 24)):
            self.go({'bluesky': fake, 'nostr': FakeClient([])}, now=NOW.replace(hour=h), seed=h)
        self.assertLessEqual(len(fake.followed), 20)
        self.assertEqual(len(set(fake.followed)), len(fake.followed))     # never the same account twice

    def test_rate_limit_pauses_48h_and_fails(self):
        fake = FakeClient([cand(i) for i in range(5)], fail=F.RateLimited('HTTP 429'))
        failed, out = self.go({'bluesky': fake, 'nostr': FakeClient([])}, now=NOW.replace(hour=23))
        self.assertEqual(failed, 1)
        p = self.store.paused('bluesky', NOW)
        self.assertTrue(p and p['until'])
        self.assertIsNone(self.store.paused('bluesky', NOW + dt.timedelta(days=3)))
        fake2 = FakeClient([cand(i) for i in range(5)])
        self.store.pause('bluesky', 'rate limit', NOW, NOW + F.RATE_PAUSE)
        self.go({'bluesky': fake2, 'nostr': FakeClient([])}, now=NOW.replace(hour=23))
        self.assertEqual(fake2.followed, [])

    def test_warning_pauses_until_cleared(self):
        fake = FakeClient([cand(i) for i in range(5)], fail=F.PlatformWarning('HTTP 403'))
        self.go({'bluesky': fake, 'nostr': FakeClient([])}, now=NOW.replace(hour=23))
        p = self.store.paused('bluesky', NOW + dt.timedelta(days=300))
        self.assertTrue(p)
        self.assertIsNone(p['until'])

    def test_classify(self):
        with self.assertRaises(F.RateLimited):
            F.classify(429, '{"error":"RateLimitExceeded"}')
        with self.assertRaises(F.PlatformWarning):
            F.classify(400, '{"error":"AccountTakedown"}')
        with self.assertRaises(F.PlatformWarning):
            F.classify(401, 'bad password')
        with self.assertRaises(RuntimeError):
            F.classify(500, 'oops')

    def test_veto_unfollows_once_only_tool_follows(self):
        fake = FakeClient([cand(i) for i in range(5)])
        self.go({'bluesky': fake, 'nostr': FakeClient([])}, now=NOW.replace(hour=23))
        victim = self.store.entries[0]['account']
        veto = {('bluesky', victim['id'])}
        fake2 = FakeClient([])
        self.go({'bluesky': fake2, 'nostr': FakeClient([])}, now=NOW.replace(hour=23), veto=veto)
        self.go({'bluesky': fake2, 'nostr': FakeClient([])}, now=NOW.replace(hour=23), veto=veto)
        self.assertEqual(fake2.unfollowed, [victim['id']])
        self.assertIn('unfollow-veto', [e['action'] for e in self.store.entries])

    def test_x_is_never_followed(self):
        with self.assertRaises(F.Skip):
            F.make_client('x', self.store)


class NoChurn(unittest.TestCase):
    def test_unfollow_only_on_veto_and_no_other_actions(self):
        src = open(os.path.join(HERE, 'follows.py'), encoding='utf-8').read()
        self.assertEqual(src.count('deleteRecord'), 1)
        self.assertEqual(len(re.findall(r'\.unfollow_vetoed\(', src)), 1)
        self.assertEqual(len(re.findall(r'contacts_minus\(', src)), 2)   # definition and the veto path
        for banned in ('app.bsky.feed.like', 'app.bsky.feed.repost', 'app.bsky.feed.post', 'chat.bsky', '/2/users/',
                       'kind=7', "'kinds': [4]", 'follow_user'):
            self.assertNotIn(banned, src)


if __name__ == '__main__':
    unittest.main()


class Discovery(unittest.TestCase):
    def test_hand_handles_from_profile(self):
        self.assertEqual(F.hand_handles('Economist. instagram.com/Some.One and threads.net/@some.one',
                                        'https://www.tiktok.com/@money_talk'),
                         {'instagram': 'some.one', 'threads': 'some.one', 'tiktok': 'money_talk'})
        self.assertEqual(F.hand_handles('see instagram.com/p/abc123 and instagram.com/reel/xyz'), {})
        self.assertEqual(F.hand_handles('nothing here'), {})

    def test_x_handle_from_profile(self):
        self.assertEqual(F.x_handle('Economist. x.com/Some_One and more'), 'some_one')
        self.assertEqual(F.x_handle('Writes on money | X: @MoneyNerd'), 'moneynerd')
        self.assertEqual(F.x_handle('https://twitter.com/abc123'), 'abc123')
        self.assertIsNone(F.x_handle('Explaining x.com/home and the intent page'))
        self.assertIsNone(F.x_handle('Box: @someone'))
        self.assertEqual(F.x_handle('', 'https://x.com/site_owner'), 'site_owner')

    def test_categories(self):
        self.assertEqual(F.categories('Professor of economics, data nerd'), ['economics', 'academic', 'data'])

    def test_record_discovered_once(self):
        with tempfile.TemporaryDirectory() as d:
            st = F.Store(d)
            c = cand(1, bio='Economist. X: @econ_one')
            self.assertTrue(st.record_discovered(c, NOW))
            self.assertFalse(st.record_discovered(c, NOW))
            self.assertFalse(F.Store(d).record_discovered(c, NOW))
            with open(os.path.join(d, 'discovered.jsonl')) as f:
                rec = json.loads(f.readline())
            self.assertEqual(rec['x_handle'], 'econ_one')
            self.assertIn('economics', rec['categories'])

    def test_seeds_from_file_and_log(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'seeds.txt'), 'w') as f:
                f.write('# research publications\nbluesky @Pub.example.com\nnostr ' + 'ab' * 32 + '\n')
            st = F.Store(d)
            st.append({'time': F.iso(NOW), 'platform': 'bluesky', 'action': 'follow',
                       'account': {'id': 'did:plc:x', 'handle': 'x.bsky.social', 'url': ''}, 'why': {}})
            self.assertEqual(st.seeds('bluesky'), [('pub.example.com', 'pub.example.com'), ('did:plc:x', 'x.bsky.social')])
            self.assertEqual(st.seeds('nostr'), [('ab' * 32, 'ab' * 32)])

    def test_network_candidates_need_evidence_like_topic(self):
        c = cand(1, 'network', bio='nothing relevant')
        self.assertFalse(F.eligible(c, cfg(), set(), set(), set(), set(), NOW)[0])
        self.assertTrue(F.eligible(cand(2, 'network'), cfg(), set(), set(), set(), set(), NOW)[0])

    def test_running_list_has_x_recommendations(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'x-recommended.jsonl'), 'w') as f:
                f.write(json.dumps({'date': F.iso(NOW), 'handle': 'econ_one', 'name': 'Econ One', 'why': 'posts',
                                    'status': 'recommended'}) + '\n')
            st = F.Store(d)
            st.write_report()
            text = open(os.path.join(d, 'FOLLOWS.md'), encoding='utf-8').read()
        self.assertIn('## 2026-12-11', text)
        self.assertIn('https://x.com/econ_one', text)
