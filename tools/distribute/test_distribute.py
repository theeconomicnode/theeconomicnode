"""Offline tests for the distribution tools. Run: python3 -m unittest discover -s tools/distribute -p 'test_*.py'"""
import datetime as dt, json, os, struct, sys, tempfile, unittest, zlib
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postqueue as q


def write_post(root, pid, toml, files=()):
    d = os.path.join(root, pid)
    os.makedirs(d)
    with open(os.path.join(d, 'post.toml'), 'w') as f:
        f.write(toml)
    for name, data in files:
        with open(os.path.join(d, name), 'wb') as f:
            f.write(data)
    return d


def png(w, h):
    raw = b''.join(b'\x00' + b'\x00' * w * 3 for _ in range(h))
    chunk = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))


BASE = '''id = "{pid}"
kind = "{kind}"
scheduled = 2027-01-14T15:00:00Z
platforms = ["bluesky", "mastodon", "nostr", "x"]
{extra}
[[parts]]
text = """{text}"""
'''


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, pid='p', kind='announcement', text='Plain text.', extra='', files=(), published=()):
        root = tempfile.mkdtemp(dir=self.root)
        write_post(root, pid, BASE.format(pid=pid, kind=kind, text=text, extra=extra), files)
        posts, errs = q.load_all(root)
        self.assertEqual(errs, [])
        return q.check_post(posts[0], set(published))

    def test_hello_post_in_repo_passes(self):
        posts, errs = q.load_all()
        self.assertEqual(errs, [])
        hello = [p for p in posts if p.id == '2026-12-hello'][0]
        self.assertEqual(q.check_post(hello), ([], []))

    def test_plain_post_ok(self):
        self.assertEqual(self.check()[0], [])

    def test_too_long_for_x_only(self):
        E, _ = self.check(text='a' * 290)
        self.assertEqual(len(E), 1)
        self.assertIn('x part 1', E[0])

    def test_urls_count_23(self):
        self.assertEqual(q.text_length('x', 'see https://theeconomicnode.com/research/some-very-long-slug-here/'), 27)
        self.assertEqual(q.text_length('mastodon', 'https://theeconomicnode.com/a-long-path-indeed/'), 23)

    def test_forbidden_wording(self):
        for bad in ('Our peer-reviewed study', 'the first ever measure', 'price target of $1m', 'Buy bitcoin now'):
            E, _ = self.check(text=bad)
            self.assertTrue(E, bad)

    def test_caution_wording_warns(self):
        E, W = self.check(text='This proves it.')
        self.assertEqual(E, [])
        self.assertTrue(W)

    def test_addresses_and_txids_blocked(self):
        for bad in ('bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq', '1BoatSLRHtKNngkdXEeobR76b53LETtpyT', '10.0.0.12', 'a' * 64):
            E, _ = self.check(text=f'look {bad}')
            self.assertTrue(E, bad)

    def test_allow_hex(self):
        h = 'ab' * 32
        E, _ = self.check(text=f'Protocol hash {h}', extra=f'allow_hex = ["{h}"]')
        self.assertEqual(E, [])

    def test_study_needs_published_source_and_claims(self):
        E, _ = self.check(kind='study', text='x')
        self.assertTrue(any('source' in e for e in E))
        src = 'source = "https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/"'
        E, _ = self.check(pid='a', kind='study', text='x', extra=src)
        self.assertTrue(any('not published' in e for e in E))
        self.assertTrue(any('claims' in e for e in E))
        claims = src + '\n[[claims]]\nclaim = "c"\nsupport = "s"\n'
        E, _ = self.check(pid='b', kind='study', text='x', extra=claims, published={'does-anyone-price-in-bitcoin'})
        self.assertEqual(E, [])

    def test_article_checks(self):
        src = 'https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/'
        base = f'source = "{src}"\n[[claims]]\nclaim = "c"\nsupport = "s"\n[article]\ntitle = "T"\nsummary = "S"\n'
        pub = {'does-anyone-price-in-bitcoin'}
        E, _ = self.check(pid='a', kind='study', text='x', extra=base + f'body = "Read it at {src}"\n', published=pub)
        self.assertEqual(E, [])
        E, _ = self.check(pid='b', kind='study', text='x', extra=base + 'body = "no link"\n', published=pub)
        self.assertTrue(any('must link' in e for e in E))
        E, _ = self.check(pid='c', kind='study', text='x', extra=base + f'body = "A guaranteed result. {src}"\n', published=pub)
        self.assertTrue(any('guarantee' in e for e in E))
        E, _ = self.check(pid='d', kind='announcement', text='x', extra='[article]\ntitle = "T"\nsummary = "S"\nbody = "b"\n')
        self.assertTrue(any('only for study' in e for e in E))

    def test_only_tests_never_expire(self):
        E, _ = self.check(extra='expires_after_hours = 0')
        self.assertTrue(any('never expire' in e for e in E))

    def test_image_rules(self):
        toml = BASE.format(pid='img', kind='announcement', text='Chart.', extra='') + \
            '[[parts.images]]\nfile = "c.png"\nalt = "short"\n'
        write_post(self.root, 'img', toml, [('c.png', png(16, 9))])
        posts, _ = q.load_all(self.root)
        E, W = q.check_post(posts[0], set())
        self.assertTrue(any('alt text' in e for e in E))
        self.assertTrue(any('Nostr has no image upload' in e for e in E))
        self.assertEqual(q.image_info(os.path.join(self.root, 'img', 'c.png')), ('image/png', 16, 9))

    def test_variant_used(self):
        toml = BASE.format(pid='v', kind='announcement', text='Default.', extra='') + \
            '[[variants.x.parts]]\ntext = "For X."\n'
        write_post(self.root, 'v', toml)
        post = q.load_all(self.root)[0][0]
        self.assertEqual(post.parts('x')[0]['text'], 'For X.')
        self.assertEqual(post.parts('bluesky')[0]['text'], 'Default.')

    def test_expiry(self):
        write_post(self.root, 'e', BASE.format(pid='e', kind='announcement', text='t', extra=''))
        post = q.load_all(self.root)[0][0]
        t = post.scheduled
        self.assertFalse(post.due(t - dt.timedelta(minutes=1)))
        self.assertTrue(post.due(t))
        self.assertFalse(post.expired(t + dt.timedelta(hours=71)))
        self.assertTrue(post.expired(t + dt.timedelta(hours=73)))


class NostrTests(unittest.TestCase):
    def test_bech32_roundtrip_and_signature(self):
        try:
            from coincurve import PrivateKey, PublicKeyXOnly
        except ImportError:
            self.skipTest('coincurve not installed')
        import platforms as P
        secret = bytes(range(1, 33))
        nsec = P.bech32_encode('nsec', secret)
        self.assertTrue(nsec.startswith('nsec1'))
        self.assertEqual(P.bech32_decode(nsec, 'nsec'), secret)
        with self.assertRaises(ValueError):
            P.bech32_decode(nsec[:-1] + ('q' if nsec[-1] != 'q' else 'p'), 'nsec')
        with mock.patch.dict(os.environ, {'NOSTR_NSEC': nsec}):
            key, pub = P.nostr_keys()
        ev = P.nostr_event(key, pub, 1, 'hello', [], created_at=1700000000)
        ser = json.dumps([0, pub, 1700000000, 1, [], 'hello'], separators=(',', ':'))
        import hashlib
        self.assertEqual(ev['id'], hashlib.sha256(ser.encode()).hexdigest())
        self.assertTrue(PublicKeyXOnly(bytes.fromhex(pub)).verify(bytes.fromhex(ev['sig']), bytes.fromhex(ev['id'])))

    def test_article_sent_before_thread_and_never_resent(self):
        try:
            import coincurve  # noqa: F401
        except ImportError:
            self.skipTest('coincurve not installed')
        import platforms as P
        src = 'https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/'
        post = q.Post('/tmp/x/post.toml', {'id': 'p', 'source': src, 'article': {'title': 'T', 'summary': 'S', 'body': src}})
        sent = []
        def fake_send(ev):
            sent.append(ev)
            if ev['kind'] == 1 and len(sent) == 4:
                raise RuntimeError('relay down')
            return ['wss://r']
        nsec = P.bech32_encode('nsec', bytes(range(1, 33)))
        with mock.patch.dict(os.environ, {'NOSTR_NSEC': nsec, 'LINK_TAGGING': ''}), mock.patch.object(P, 'nostr_send', fake_send):
            out = P.nostr(post, [{'text': 'one'}])
            self.assertEqual([e['kind'] for e in sent], [30023, 1])
            self.assertTrue(out[0]['id'].startswith('naddr1') and 'nostr:naddr1' in sent[1]['content'])
            self.assertIn(['d', 'research-does-anyone-price-in-bitcoin'], sent[0]['tags'])
            with self.assertRaises(P.Partial) as cm:
                P.nostr(post, [{'text': 'one'}])
            self.assertEqual(len(cm.exception.sent), 1)

    def test_known_npub(self):
        import platforms as P
        # NIP-19 test vector
        pub = '3bf0c63fcb93463407af97a5e5ee64fa883d107ef9e558472c4eb9aaaefa459d'
        self.assertEqual(P.bech32_encode('npub', bytes.fromhex(pub)),
                         'npub180cvv07tjdrrgpa0j7j7tmnyl2yr6yr7l8j4s3evf6u64th6gkwsyjh6w6')


class PublishTests(unittest.TestCase):
    """The publisher with every network call replaced: checks state handling, expiry, approval and partial threads."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.queue = os.path.join(self.tmp.name, 'queue')
        self.state = os.path.join(self.tmp.name, 'state')
        os.makedirs(self.queue)
        import publish, platforms
        self.publish, self.P = publish, platforms
        now = dt.datetime.now(dt.timezone.utc)
        due = (now - dt.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%M:%SZ')
        old = (now - dt.timedelta(hours=100)).strftime('%Y-%m-%dT%H:%M:%SZ')
        for pid, when in (('due', due), ('old', old)):
            write_post(self.queue, pid, BASE.format(pid=pid, kind='announcement', text='t', extra='')
                       .replace('2027-01-14T15:00:00Z', when).replace(', "nostr", "x"', ''))
        self.sent = []

    def tearDown(self):
        self.tmp.cleanup()

    def run_publish(self, env, fail=None, approved=True):
        def fake(platform):
            def send(post, parts):
                if fail == platform:
                    raise RuntimeError('boom')
                if fail == platform + '-partial':
                    raise self.P.Partial([{'url': 'u1', 'id': 'i1'}], 'boom')
                self.sent.append((post.id, platform))
                return [{'url': f'https://{platform}/{post.id}', 'id': 'id1'}]
            return send
        pubs = {p: fake(p) for p in q.PLATFORMS + q.MIRRORS}
        env = {'DISTRIBUTION_ENABLED': 'true', **env}
        with mock.patch.dict(os.environ, env, clear=True), \
             mock.patch.object(q, 'QUEUE', self.queue), \
             mock.patch.object(q, 'load_all', lambda queue=None: q.__dict__['_orig_load'](self.queue)), \
             mock.patch.object(self.P, 'PUBLISHERS', pubs), \
             mock.patch.object(self.publish, 'approval', lambda path: (approved, 'test')), \
             mock.patch.object(self.publish, 'PROFILE', '/nonexistent'):
            return self.publish.main(['--state', self.state])

    @classmethod
    def setUpClass(cls):
        q._orig_load = q.load_all

    def test_sends_once_and_skips_expired(self):
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.assertEqual(self.run_publish(env), 0)
        self.assertEqual(self.sent, [('due', 'bluesky')])
        rec = json.load(open(os.path.join(self.state, 'posts', 'old', 'bluesky.json')))
        self.assertEqual(rec['status'], 'skipped')
        self.assertEqual(self.run_publish(env), 0)
        self.assertEqual(self.sent, [('due', 'bluesky')])          # not sent twice

    def test_disabled_sends_nothing(self):
        env = {'DISTRIBUTION_ENABLED': 'false', 'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.run_publish(env)
        self.assertEqual(self.sent, [])
        self.assertFalse(os.path.exists(os.path.join(self.state, 'posts')))

    def test_unapproved_sends_nothing(self):
        self.run_publish({'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}, approved=False)
        self.assertEqual(self.sent, [])

    def test_holds_do_not_fail_the_run_but_faults_do(self):
        # outside audit phase 5 (founder, Dec 30, 2026): a held post is recorded, not reported as a broken publisher
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        review = lambda held: mock.patch.object(q, 'check_review', lambda post: (['outside review F1 (major)'], []) if post.id in held else ([], []))
        holds = lambda: json.load(open(os.path.join(self.state, 'holds.json')))
        future = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=2)).strftime('%Y-%m-%dT%H:%M:%SZ')
        write_post(self.queue, 'later', f'id = "later"\nkind = "announcement"\nscheduled = {future}\nplatforms = ["bluesky"]\n[[parts]]\ntext = "A later plain post."\n')
        with review({'due', 'later'}):
            self.assertEqual(self.run_publish(env), 0)
            self.assertEqual(self.sent, [])
            first = holds()
            self.assertEqual(set(first), {'due', 'later'})
            self.assertIn('outside review F1', first['due']['reason'])
            self.assertEqual(self.run_publish(env), 0)
            self.assertEqual(holds(), first)                              # "since" is kept, nothing rewritten
        with review({'later'}):
            self.assertEqual(self.run_publish(env, fail='bluesky'), 1)    # a hold never hides a real failure
            self.assertEqual(set(holds()), {'later'})
            self.assertEqual(self.run_publish(env), 0)
        with review({'due'}):
            self.assertEqual(self.run_publish(env), 0)
            self.assertEqual(holds(), {})                                 # already sent: nothing left to hold
        with review({'later'}), mock.patch.object(q, 'check_post', lambda post, pub=None: (['too long'], [])):
            self.assertEqual(self.run_publish(env), 1)                    # a post that is broken, not held, still fails

    def test_a_mirror_still_waiting_is_held_and_a_bad_slot_does_not_stop_the_others(self):
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p', 'THREADS_ENABLED': 'true', 'BUFFER_API_KEY': 'k', 'BUFFER_CHANNEL_THREADS': 'c'}
        with mock.patch.object(q, 'mirror_platforms', lambda post: ['threads'] if post.id == 'due' else []):
            self.publish.State(self.state).put('due', 'bluesky', {'status': 'posted', 'ids': ['i'], 'urls': ['u']})
            with mock.patch.object(self.P, 'configured', lambda p: p in ('bluesky', 'threads')), \
                 mock.patch.object(q, 'check_review', lambda post: (['outside review F1 (major)'], []) if post.id == 'due' else ([], [])):
                self.assertEqual(self.run_publish(env), 0)
        self.assertEqual(json.load(open(os.path.join(self.state, 'holds.json')))['due']['platforms'], ['threads'])
        write_post(self.queue, 'bad', 'id = "bad"\nkind = "study"\nscheduled = 2027-01-14T15:00:00\nplatforms = ["bluesky"]\n[[parts]]\ntext = "x"\n')
        with mock.patch.object(self.publish, 'voice_released', lambda: set()):
            self.assertEqual(self.run_publish({'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}), 1)
        self.assertTrue(os.path.exists(os.path.join(self.state, 'holds.json')))

    def test_x_needs_switch(self):
        x = {'X_CLIENT_ID': 'a', 'X_CLIENT_SECRET': 'b', 'X_REFRESH_TOKEN': 'c', 'X_TOKEN_KEY': 'd'}
        with mock.patch.dict(os.environ, x, clear=True):
            self.assertFalse(self.P.configured('x'))
        with mock.patch.dict(os.environ, {**x, 'X_ENABLED': 'true'}, clear=True):
            self.assertTrue(self.P.configured('x'))

    def test_failure_retried_then_stops(self):
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        for n in range(1, 5):
            self.assertEqual(self.run_publish(env, fail='bluesky'), 1 if n <= 3 else 0)
        rec = json.load(open(os.path.join(self.state, 'posts', 'due', 'bluesky.json')))
        self.assertEqual(rec['attempts'], 3)

    def test_partial_never_retried(self):
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.assertEqual(self.run_publish(env, fail='bluesky-partial'), 1)
        self.assertEqual(self.run_publish(env), 0)
        self.assertEqual(self.sent, [])
        rec = json.load(open(os.path.join(self.state, 'posts', 'due', 'bluesky.json')))
        self.assertEqual(rec['status'], 'partial')


    def test_video_waits_for_switch(self):
        now = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)
        d = write_post(self.queue, 'vid', f'''id = "vid"
kind = "video"
scheduled = {now:%Y-%m-%dT%H:%M:%SZ}
platforms = ["bluesky"]
[video]
file = "v.mp4"
title = "A title"
alt = "Captioned video of two published charts with their published captions."
[[parts]]
text = "t"
''', [('v.mp4', b'0' * 100)])
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.run_publish(env)
        self.assertNotIn(('vid', 'bluesky'), self.sent)
        self.age('due', 'bluesky')          # outside the steady-stream gap after the text post
        self.run_publish({**env, 'VIDEO_ENABLED': 'true'})
        self.assertIn(('vid', 'bluesky'), self.sent)

    def age(self, pid, platform, minutes=None):
        """Moves a sent record back in time, as if it went out before the steady-stream gap."""
        f = os.path.join(self.state, 'posts', pid, f'{platform}.json')
        rec = json.load(open(f))
        rec['recorded_at'] = rec['sent_at'] = (dt.datetime.now(dt.timezone.utc)
                                               - dt.timedelta(minutes=minutes or self.publish.PLATFORM_GAP_MINUTES + 1)).isoformat()
        json.dump(rec, open(f, 'w'))

    def test_two_posts_never_reach_one_platform_together(self):
        # Founder, Dec 26, 2026: a steady stream on each platform, never two separate posts at the same time. Two due
        # posts (a late run catching up, or two slots close together): one goes now, the other waits out the gap.
        due = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=30)).strftime('%Y-%m-%dT%H:%M:%SZ')
        write_post(self.queue, 'second', f'id = "second"\nkind = "announcement"\nscheduled = {due}\n'
                   'platforms = ["bluesky", "nostr"]\n[[parts]]\ntext = "Another plain post."\n')
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.run_publish(env)
        self.assertEqual(self.sent, [('due', 'bluesky')])                 # the earlier slot first, and only that one
        self.sent.clear()
        self.run_publish(env)
        self.assertEqual(self.sent, [])                                   # still inside the gap
        self.age('due', 'bluesky', minutes=self.publish.PLATFORM_GAP_MINUTES - 5)
        self.run_publish(env)
        self.assertEqual(self.sent, [])
        self.age('due', 'bluesky')
        self.run_publish(env)
        self.assertEqual(self.sent, [('second', 'bluesky')])

    def test_a_failed_send_or_a_pin_holds_no_other_post_back(self):
        due = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=30)).strftime('%Y-%m-%dT%H:%M:%SZ')
        write_post(self.queue, 'second', f'id = "second"\nkind = "announcement"\nscheduled = {due}\n'
                   'platforms = ["bluesky"]\n[[parts]]\ntext = "Another plain post."\n')
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.run_publish(env, fail='bluesky')
        second = json.load(open(os.path.join(self.state, 'posts', 'second', 'bluesky.json')))
        self.assertEqual(second['status'], 'failed')                      # it was tried: the first failure did not start a gap
        # A record rewritten later (a pin) keeps its sent_at, so it does not look freshly sent.
        st = self.publish.State(self.state)
        old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=5)).isoformat(timespec='seconds')
        st.put('pinned', 'bluesky', {'status': 'posted', 'sent_at': old, 'pinned': True})
        self.assertEqual(self.publish.platform_last_sent(st)['bluesky'].isoformat(timespec='seconds'), old)
        self.assertNotIn('bluesky', self.publish.platform_last_sent(st, skip={'pinned'}))   # a deleted post does not count

    def test_youtube_and_email_need_switches(self):
        yt = {'YOUTUBE_CLIENT_ID': 'a', 'YOUTUBE_CLIENT_SECRET': 'b', 'YOUTUBE_REFRESH_TOKEN': 'c'}
        with mock.patch.dict(os.environ, yt, clear=True):
            self.assertFalse(self.P.configured('youtube'))
        with mock.patch.dict(os.environ, {**yt, 'YOUTUBE_ENABLED': 'true'}, clear=True):
            self.assertTrue(self.P.configured('youtube'))
        with mock.patch.dict(os.environ, {'BUTTONDOWN_API_KEY': 'k'}, clear=True):
            self.assertFalse(self.P.configured('email'))
        with mock.patch.dict(os.environ, {'BUTTONDOWN_API_KEY': 'k', 'EMAIL_ENABLED': 'true'}, clear=True):
            self.assertTrue(self.P.configured('email'))

    def test_mirrors_need_buffer_and_switch(self):
        env = {'BLUESKY_HANDLE': 'h', 'BLUESKY_APP_PASSWORD': 'p'}
        self.run_publish({**env, 'BUFFER_API_KEY': 'k'})                  # key alone: no mirror goes out
        self.assertEqual([s for s in self.sent if s[1] in q.MIRRORS], [])
        self.run_publish({**env, 'BUFFER_API_KEY': 'k', 'THREADS_ENABLED': 'true', 'FACEBOOK_ENABLED': 'true'})
        # Mirrors catch up on older posts, oldest first, one send per mirror per run (founder, Dec 14, 2026).
        self.assertIn(('old', 'threads'), self.sent)
        self.assertNotIn(('old', 'facebook'), self.sent)                  # Facebook is gone: never a target
        self.assertNotIn(('due', 'threads'), self.sent)                   # spaced: MIRROR_GAP_HOURS after the last one
        self.assertNotIn(('old', 'instagram'), self.sent)                 # no image: Instagram is not a target
        self.assertNotIn(('old', 'tiktok'), self.sent)                    # not a video
        self.sent.clear()
        self.run_publish({**env, 'BUFFER_API_KEY': 'k', 'THREADS_ENABLED': 'true', 'FACEBOOK_ENABLED': 'true'})
        self.assertEqual([s for s in self.sent if s[1] in q.MIRRORS], [])  # still inside the gap
        for pid in ('old',):
            for m in ('threads',):
                f = os.path.join(self.state, 'posts', pid, f'{m}.json')
                rec = json.load(open(f))
                rec['recorded_at'] = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=__import__("publish").MIRROR_GAP_HOURS + 1)).isoformat()
                json.dump(rec, open(f, 'w'))
        self.run_publish({**env, 'BUFFER_API_KEY': 'k', 'THREADS_ENABLED': 'true', 'FACEBOOK_ENABLED': 'true'})
        self.assertIn(('due', 'threads'), self.sent)

    def test_mirror_targets_and_parts(self):
        now = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)
        d = write_post(self.queue, 'short', f'''id = "short"
kind = "video"
scheduled = {now:%Y-%m-%dT%H:%M:%SZ}
platforms = ["youtube"]
[video]
file = "short.mp4"
synthetic = true
title = "A title"
alt = "Vertical narrated Short of a published chart with subtitles of published sentences."
[[parts]]
text = "A published sentence. https://theeconomicnode.com/research/x/"
''', [('short.mp4', b'0' * 100)])
        post = q.Post(os.path.join(d, 'post.toml'), q.tomllib.load(open(os.path.join(d, 'post.toml'), 'rb')))
        self.assertEqual(q.mirror_platforms(post), ['tiktok', 'instagram'])
        text = q.mirror_parts(post, 'tiktok')[0]['text']
        self.assertIn(q.AI_VOICE_NOTE, text)
        self.assertTrue(text.endswith('\n\n#Bitcoin'))                         # one #Bitcoin (founder, Dec 15, 2026)
        self.assertEqual(text.count('#'), 1)
        self.assertEqual(q.with_hashtag('A post.', 'x'), 'A post.')          # never on X
        self.assertEqual(q.short_links('See https://theeconomicnode.com/research/nope/', 'instagram'),
                         'See https://theeconomicnode.com/research/nope/')  # unknown study: unchanged
        self.assertEqual(q.short_links('https://theeconomicnode.com/research/x/', 'bluesky'),
                         'https://theeconomicnode.com/research/x/')         # only Instagram and TikTok
        post.data['video']['release'] = 'r1'                              # long narrated 16:9 video: YouTube only
        self.assertEqual(q.mirror_platforms(post), [])
        post.kind = 'test'
        self.assertEqual(q.mirror_platforms(post), [])


class VideoTitleTests(unittest.TestCase):
    # Founder, Dec 26, 2026: two videos of one study with the same title looked like one video posted twice.
    def post(self, pid, title, platforms, when):
        return type('P', (), {'id': pid, 'data': {'video': {'title': title}}, 'platforms': platforms, 'scheduled': when})()

    def test_two_videos_may_not_share_a_title_on_a_platform(self):
        import check
        new = check.VIDEO_TITLE_RULE_FROM + dt.timedelta(days=1); old = check.VIDEO_TITLE_RULE_FROM - dt.timedelta(days=3)
        a = self.post('a', 'T', ['youtube'], new); b = self.post('b', 'T', ['youtube', 'x'], old)
        c = self.post('c', 'T', ['bluesky'], new); d = self.post('d', 'The finding: T', ['youtube'], new)
        self.assertTrue(check.same_video_title(a, [a, b, c, d]))           # same title as a sent video on YouTube
        self.assertEqual(check.same_video_title(b, [a, b, c, d]), [])      # went out before the rule: left alone
        self.assertEqual(check.same_video_title(c, [a, b, c, d]), [])      # no shared platform
        self.assertEqual(check.same_video_title(d, [a, b, c, d]), [])
        e = self.post('e', 'T', ['youtube'], dt.datetime(2027, 1, 5))    # a date with no time zone is reported elsewhere, never a crash
        self.assertEqual(check.same_video_title(e, [a, e]), [])

    def test_each_format_has_its_own_label_and_fits_youtube(self):
        import package
        sys.path.insert(0, os.path.join(package.q.ROOT, 'tools', 'media'))
        import shorts
        titles = {package.video_title(f, 'A study title') for f in package.VIDEO_LABELS}
        titles.add(package.video_title(None, 'A study title', shorts.ANGLES['limits']))
        self.assertEqual(len(titles), 5)
        long = package.video_title('narrated', 'word ' * 40)
        self.assertLessEqual(len(long), 100); self.assertTrue(long.startswith('Full study, read aloud: '))


class NoTextOnlyTests(unittest.TestCase):
    # Founder, Dec 28, 2026: "no text only". Every post carries a graphic in its first part on every platform.
    def post(self, parts, when, kind='study', video=None, platforms=('bluesky', 'x')):
        return type('P', (), {'id': 'p', 'kind': kind, 'data': {'video': video} if video else {}, 'platforms': list(platforms),
                              'scheduled': when, 'parts': lambda self, pl: parts.get(pl, parts.get('*', []))})()

    def test_a_scheduled_post_needs_a_graphic_on_every_platform(self):
        import check
        new = check.NO_TEXT_ONLY_FROM + dt.timedelta(days=1); old = check.NO_TEXT_ONLY_FROM - dt.timedelta(days=3)
        pic, bare, link = {'text': 'a', 'images': [{'file': 'c.png'}]}, {'text': 'a'}, {'text': 'link'}
        self.assertEqual(check.text_only(self.post({'*': [pic, link]}, new)), [])            # link-only second part is fine
        e = check.text_only(self.post({'bluesky': [pic], 'x': [bare]}, new))
        self.assertTrue(e and 'x' in e[0] and 'bluesky' not in e[0].split(':')[0])            # the platform without it is named
        self.assertTrue(check.text_only(self.post({'*': [bare, pic]}, new)))                  # the picture belongs in the first part
        self.assertEqual(check.text_only(self.post({'*': [bare]}, old)), [])                  # sent before the rule: left alone
        self.assertEqual(check.text_only(self.post({'*': [bare]}, new, video={'file': 'v.mp4'})), [])   # a video is its graphic
        self.assertEqual(check.text_only(self.post({'*': [bare]}, new, kind='test')), [])
        self.assertEqual(check.text_only(self.post({'*': [bare]}, dt.datetime(2027, 1, 5))), [])   # no time zone: reported elsewhere


class VideoEmailCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def errors(self, toml, files=()):
        import shutil
        shutil.rmtree(os.path.join(self.root, 'p'), ignore_errors=True)
        write_post(self.root, 'p', toml, files)
        posts, _ = q.load_all(self.root)
        return q.check_post(posts[0], set())[0]

    def test_video_rules(self):
        head = 'id = "p"\nkind = "video"\nscheduled = 2027-01-14T15:00:00Z\nplatforms = ["bluesky", "youtube"]\n'
        ok = head + '[video]\nfile = "v.mp4"\ntitle = "T"\nalt = "Captioned video of two published charts with captions."\n[[parts]]\ntext = "t"\n'
        self.assertEqual(self.errors(ok, [('v.mp4', b'0')]), [])
        self.assertTrue(any('not found' in e for e in self.errors(ok)))
        nostr = ok.replace('["bluesky", "youtube"]', '["bluesky", "nostr"]')
        self.assertTrue(any('links the YouTube upload' in e for e in self.errors(nostr, [('v.mp4', b'0')])))
        both = ok.replace('["bluesky", "youtube"]', '["bluesky", "youtube", "nostr"]')
        self.assertEqual(self.errors(both, [('v.mp4', b'0')]), [])
        sib = nostr.replace('title = "T"', 'title = "T"\nyoutube_from = "no-such-post"')
        self.assertTrue(any('names no queued post' in e for e in self.errors(sib, [('v.mp4', b'0')])))
        email = ok.replace('["bluesky", "youtube"]', '["youtube", "email"]')
        self.assertTrue(any('video posts go only' in e for e in self.errors(email, [('v.mp4', b'0')])))
        noalt = ok.replace('alt = "Captioned video of two published charts with captions."', 'alt = "short"')
        self.assertTrue(any('video.alt' in e for e in self.errors(noalt, [('v.mp4', b'0')])))

    def test_release_video_rules(self):
        """A long narrated video lives in a GitHub release: YouTube only, synthetic flag, sha256 from episode.json."""
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, 'media', 'e'))
            json.dump({'release': 'media-e-1', 'assets': {'video.mp4': {'sha256': 'a' * 64}}},
                      open(os.path.join(root, 'media', 'e', 'episode.json'), 'w'))
            head = 'id = "p"\nkind = "video"\nscheduled = 2027-01-14T15:00:00Z\nplatforms = ["youtube"]\n'
            ok = (head + '[video]\nfile = "video.mp4"\nrelease = "media-e-1"\nsha256 = "' + 'a' * 64 + '"\nsynthetic = true\n'
                  'title = "T"\nalt = "Narrated video of a published study read by a disclosed AI voice."\n[[parts]]\ntext = "t"\n')
            with mock.patch.object(q, 'ROOT', root):
                self.assertEqual(self.errors(ok), [])
                self.assertTrue(any('sha256' in e for e in self.errors(ok.replace('a' * 64, 'b' * 64))))
                self.assertTrue(any('youtube only' in e for e in self.errors(ok.replace('["youtube"]', '["youtube", "x"]'))))
                self.assertTrue(any('synthetic = true' in e for e in self.errors(ok.replace('synthetic = true\n', ''))))

    def test_email_needs_article(self):
        t = ('id = "p"\nkind = "announcement"\nscheduled = 2027-01-14T15:00:00Z\nplatforms = ["email"]\n'
             '[[parts]]\ntext = "t"\n')
        E = self.errors(t)
        self.assertTrue(any('email sends the [article]' in e for e in E))
        self.assertTrue(any('only for correction posts' in e for e in E))


class PackageTests(unittest.TestCase):
    def test_package_passes_check(self):
        import package
        with tempfile.TemporaryDirectory() as root:
            sd = os.path.join(root, 'studies', 's')
            os.makedirs(os.path.join(sd, 'outputs'))
            with open(os.path.join(sd, 'outputs', 'c.png'), 'wb') as f:
                f.write(png(1200, 675))
            json.dump({'studies': [{'slug': 's', 'title': 'A test study', 'published': True, 'summary': 'Synthetic.'}],
                       'corrections': []}, open(os.path.join(root, 'studies.json'), 'w'))
            json.dump({'slug': 's', 'version': '1.0', 'date': '2027-01-14', 'question': 'Does X rise?',
                       'short_answer': 'No confirmed rise in this synthetic test.', 'finding_sentence': 'In this synthetic test, X did not clearly rise.', 'finding_type': 'null',
                       'unit': 'outputs per day', 'population': 'all outputs', 'period': '2016 to 2025',
                       'limitations': ['Synthetic data; says nothing about Bitcoin.'],
                       'discovery': {'number': '0 → 0', 'sentence': 'No confirmed rise in this synthetic test.'},
                       'charts': [{'file': 'c.png', 'caption': 'A synthetic chart caption.',
                                   'alt': 'Blank synthetic test image standing in for a published chart card.'}]},
                      open(os.path.join(sd, 'study.json'), 'w'))
            with mock.patch.object(q, 'ROOT', root):
                package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--reason', 'test without media'])
                posts, errs = q.load_all(os.path.join(root, 'queue'))
                self.assertEqual(errs, [])
                self.assertEqual(sorted(p.id for p in posts), ['2027-01-14-s-discovery', '2027-01-14-s-thread'])
                self.assertEqual(q.check_slots(posts), [])
                for p in posts:
                    self.assertEqual(q.check_post(p, {'s'})[0], [], p.id)
                thread = [p for p in posts if p.id.endswith('thread')][0]
                self.assertNotIn('email', thread.platforms)    # the weekly digest emails subscribers instead
                xp = [x['text'] for x in thread.parts('x')]       # founder, Dec 28, 2026: the link only in the last part
                self.assertNotIn('https://', ''.join(xp[:-1])); self.assertEqual(sum('https://' in t for t in xp), 1)
                self.assertIn('https://', xp[-1])
                # Package manifest (founder, Dec 19, 2026): every expected asset, skipped ones with the reason
                import check as C, tomllib
                man = tomllib.load(open(os.path.join(root, 'queue', '2027-01-14-s-thread', 'package.toml'), 'rb'))
                got = {x['name']: (x['status'], x['note']) for x in man['asset']}
                self.assertEqual(got['thread'][0], 'completed')
                self.assertEqual(got['video'], ('skipped', 'test without media'))
                self.assertEqual(got['narrated'], ('skipped', 'test without media'))
                self.assertEqual(C.check_manifests(os.path.join(root, 'queue')), ([], []))
                # A hand edit of a generated post is never overwritten silently (founder, Dec 19, 2026)
                tp = os.path.join(root, 'queue', '2027-01-14-s-thread', 'post.toml')
                self.assertFalse(package.hand_edited(tp))
                open(tp, 'a').write('# a note\n')
                self.assertTrue(package.hand_edited(tp))
                with self.assertRaises(SystemExit):
                    package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--reason', 'x'])
                package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--reason', 'x', '--force'])
                self.assertFalse(package.hand_edited(tp))
                # a skip without its reason is refused
                with self.assertRaises(SystemExit):
                    package.main([sd, '--queue', os.path.join(root, 'queue'), '--no-video', '--no-media', '--force'])

    def test_manifest_lists_missing_and_refuses_unexplained_skips(self):
        import check as C
        with tempfile.TemporaryDirectory() as root:
            d = os.path.join(root, '2027-01-14-s-thread'); os.makedirs(d)
            open(os.path.join(d, 'package.toml'), 'w').write(
                'slug = "s"\n[[asset]]\nname = "video"\nstatus = "missing"\nnote = "over cap"\n'
                '[[asset]]\nname = "narrated"\nstatus = "skipped"\nnote = ""\n')
            E, N = C.check_manifests(root)
            self.assertTrue(any('without a reason' in e for e in E))
            self.assertTrue(any('video is MISSING' in n for n in N))

    def test_narrated_video_estimate_and_optional_trim(self):
        import video as V
        spec = {'title': 'x ' * 20, 'summary': 'y ' * 16, 'slides': [{'caption': 'w ' * 39}, {'caption': 'w ' * 40},
                                                                     {'caption': 'w ' * 37}]}
        self.assertGreater(V.estimate_narrated(spec), V.EST_MAX_NARRATED)   # #6 before PR 595: 173 words, 91 s
        self.assertIsNone(V.without_optional(spec))                           # nothing optional: never trimmed
        spec['slides'][1]['optional'] = True
        short = V.without_optional(spec)
        self.assertEqual(len(short['slides']), 2)
        self.assertLessEqual(V.estimate_narrated(short), V.EST_MAX_NARRATED)

    def test_refuses_unpublished(self):
        import package
        with tempfile.TemporaryDirectory() as root:
            sd = os.path.join(root, 'studies', 's'); os.makedirs(sd)
            json.dump({'studies': [{'slug': 's', 'published': False}], 'corrections': []}, open(os.path.join(root, 'studies.json'), 'w'))
            json.dump({'slug': 's'}, open(os.path.join(sd, 'study.json'), 'w'))
            with mock.patch.object(q, 'ROOT', root), self.assertRaises(SystemExit):
                package.main([sd])


class ReviewRoundTests(unittest.TestCase):
    """Founder, Dec 19, 2026: at most three outside-review rounds per post."""
    def test_rounds_count_only_after_an_open_critical_and_cap_at_three(self):
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'post.toml')
            post = q.Post(path, {'id': 'x'})
            post.dir = d

            def version(text, rnd, critical):
                open(path, 'w').write(text)
                rec = {'post_sha256': 'old', 'round': rnd,
                       'findings': [{'id': 'F1', 'severity': 'critical' if critical else 'minor'}], 'responses': {}}
                json.dump(rec, open(os.path.join(d, 'review.json'), 'w'))
            version('a', 1, True)
            self.assertEqual(q.review_round(post), 2)
            version('b', 2, False)
            self.assertEqual(q.review_round(post), 1)      # a clean review resets the count
            version('c', 3, True)
            self.assertEqual(q.review_round(post), 4)
            with mock.patch.object(q, 'needs_review', return_value=True):
                E, W = q.check_review(post)
            self.assertTrue(any('REVIEW ROUND CAP' in e for e in E))   # an error: held or escalated, never left to miss its slot
            rec = json.load(open(os.path.join(d, 'review.json')))
            rec['post_sha256'] = hashlib.sha256(open(path, 'rb').read()).hexdigest()
            json.dump(rec, open(os.path.join(d, 'review.json'), 'w'))
            self.assertEqual(q.review_round(post), 3)      # the version that was reviewed keeps its round
            # with two records, the newest decides, whatever their rounds
            os.makedirs(os.path.join(d, 'r', 'x'))
            with mock.patch.object(q, 'REVIEWS', os.path.join(d, 'r')):
                json.dump({'post_sha256': 'older', 'round': 3, 'reviewed_at': '2026-12-19T01:00:00Z',
                           'findings': [{'id': 'F1', 'severity': 'critical'}], 'responses': {}},
                          open(os.path.join(d, 'review.json'), 'w'))
                json.dump({'post_sha256': 'newer', 'round': 1, 'reviewed_at': '2026-12-19T09:00:00Z',
                           'findings': [{'id': 'F1', 'severity': 'critical'}], 'responses': {}},
                          open(os.path.join(d, 'r', 'x', 'review.json'), 'w'))
                self.assertEqual(q.review_round(post), 2)


class MetricsTests(unittest.TestCase):
    def test_report_from_records(self):
        import metrics
        with tempfile.TemporaryDirectory() as st:
            now = dt.datetime.now(dt.timezone.utc)
            for i, (pid, hook) in enumerate((('a', 'question'), ('b', 'number'), ('old', 'x'))):
                d = os.path.join(st, 'posts', pid)
                os.makedirs(d)
                when = now - dt.timedelta(days=200 if pid == 'old' else i + 8)
                json.dump({'status': 'posted', 'urls': [f'https://bsky.app/{pid}'], 'ids': [f'at://{pid}'],
                           'labels': {'hook': hook}, 'kind': 'study', 'scheduled': when.isoformat(),
                           'recorded_at': when.isoformat()}, open(os.path.join(d, 'bluesky.json'), 'w'))
            def fake(recs):
                for r in recs:
                    r['counts'] = {'likes': 3, 'reposts': 1, 'replies': 0, 'quotes': 0}
            with mock.patch.dict(metrics.COLLECT, {'bluesky': fake}), mock.patch.dict(os.environ, {}, clear=True):
                self.assertEqual(metrics.main(['--state', st]), 0)
            rep = open(os.path.join(st, 'metrics', 'REPORT.md')).read()
            self.assertIn('| [a](https://bsky.app/a) | bluesky', rep)
            self.assertNotIn('[old]', rep)                     # outside the 90-day window
            self.assertIn('| bluesky | hook | question | 1 (too few) | 4 | 4.0 |', rep)

    def test_link_tagging(self):
        import platforms as P
        self.assertEqual(P.tag_url('https://theeconomicnode.com/research/x/', 'x', 'p1'),
                         'https://theeconomicnode.com/research/x/?ref=x&campaign=p1')
        self.assertEqual(P.tag_url('https://theeconomicnode.com/a/#s', 'nostr', 'p1'),
                         'https://theeconomicnode.com/a/?ref=nostr#s')
        self.assertEqual(P.tag_url('https://example.org/', 'x', 'p1'), 'https://example.org/')
        with mock.patch.dict(os.environ, {'LINK_TAGGING': 'true'}):
            self.assertEqual(P.tag_text('see https://theeconomicnode.com/.', 'mastodon', 'p'),
                             'see https://theeconomicnode.com/?ref=mastodon&campaign=p.')
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(P.tag_text('see https://theeconomicnode.com/', 'x', 'p'), 'see https://theeconomicnode.com/')

    def test_labels_checked(self):
        with tempfile.TemporaryDirectory() as root:
            write_post(root, 'l', BASE.format(pid='l', kind='announcement', text='t',
                                              extra='[labels]\nexperiment = "hooks"\ntopic = "fees"\n'))
            E, _ = q.check_post(q.load_all(root)[0][0], set())
            self.assertTrue(any('labels' in e for e in E))
            self.assertTrue(any('arm' in e for e in E))


class SubmitTests(unittest.TestCase):
    def setUp(self):
        import submit
        self.s = submit
        self.targets = {'a/list': {'repo': 'a/list', 'files': ['README.md'], 'status': 'verified'},
                        'b/list': {'repo': 'b/list', 'files': ['README.md'], 'status': 'candidate'}}
        self.src = 'https://theeconomicnode.com/research/does-anyone-price-in-bitcoin/'
        self.sub = {'_name': 's1', 'id': 's1', 'target': 'a/list', 'file': 'README.md', 'source': self.src,
                    'anchor': '## Research', 'entry': f'- [Does anyone price in bitcoin?]({self.src})',
                    'title': 'Add a study', 'body': 'Aggregate measurement study.',
                    'scheduled': dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc)}

    def test_valid(self):
        self.assertEqual(self.s.check_sub(self.sub, self.targets, {'does-anyone-price-in-bitcoin'}), [])

    def test_unpublished_unverified_and_wording_blocked(self):
        E = self.s.check_sub(self.sub, self.targets, set())
        self.assertTrue(any('not published' in e for e in E))
        E = self.s.check_sub({**self.sub, 'target': 'b/list'}, self.targets, {'does-anyone-price-in-bitcoin'})
        self.assertTrue(any('not verified' in e for e in E))
        E = self.s.check_sub({**self.sub, 'target': 'c/list'}, self.targets, {'does-anyone-price-in-bitcoin'})
        self.assertTrue(any('allowlist' in e for e in E))
        E = self.s.check_sub({**self.sub, 'body': 'The first ever study of this.'}, self.targets,
                             {'does-anyone-price-in-bitcoin'})
        self.assertTrue(any('wording' in e for e in E))

    def test_insert_entry(self):
        self.assertEqual(self.s.insert_entry('# L\n## Research\n- old\n', '## Research', '- new'),
                         '# L\n## Research\n- new\n- old\n')
        with self.assertRaises(ValueError):
            self.s.insert_entry('x\nx\n', 'x', '- new')

    def test_repo_submissions_pass(self):
        self.assertEqual(self.s.main(['--check']), 0)


class SubmitGateTests(unittest.TestCase):
    def test_nothing_opened_below_eight_studies(self):
        import submit
        with tempfile.TemporaryDirectory() as st, \
             mock.patch.object(submit.q, 'published_slugs', lambda: {'a', 'b'}), \
             mock.patch.object(submit, 'open_pr', side_effect=AssertionError('must not open')), \
             mock.patch.dict(os.environ, {'DISTRIBUTION_ENABLED': 'true', 'SUBMISSIONS_ENABLED': 'true'}, clear=True):
            self.assertEqual(submit.main(['--state', st]), 0)


class XTokenTests(unittest.TestCase):
    def test_refresh_rotates_and_is_stored_encrypted(self):
        try:
            from cryptography.fernet import Fernet
        except ImportError:
            self.skipTest('cryptography not installed')
        import platforms as P
        key = Fernet.generate_key().decode()
        seen = []

        class Resp:
            def __init__(self, ok, body): self.ok, self._b, self.status_code, self.text = ok, body, 200 if ok else 400, ''
            def json(self): return self._b

        def fake_post(url, timeout, auth, data):
            seen.append(data['refresh_token'])
            n = len(seen)
            return Resp(True, {'access_token': f'acc{n}', 'refresh_token': f'ref{n}'})

        with tempfile.TemporaryDirectory() as st, \
             mock.patch.dict(os.environ, {'X_CLIENT_ID': 'id', 'X_CLIENT_SECRET': 's', 'X_REFRESH_TOKEN': 'start',
                                          'X_TOKEN_KEY': key}, clear=True), \
             mock.patch('requests.post', fake_post):
            P.STATE_DIR, P._x_token = st, None
            self.assertEqual(P.x_access_token(), 'acc1')
            self.assertEqual(P.x_access_token(), 'acc1')          # cached within a run
            raw = open(os.path.join(st, 'x', 'refresh.enc'), 'rb').read()
            self.assertNotIn(b'ref1', raw)                          # encrypted at rest
            self.assertEqual(Fernet(key.encode()).decrypt(raw), b'ref1')
            P._x_token = None                                       # next run uses the stored token
            self.assertEqual(P.x_access_token(), 'acc2')
            self.assertEqual(seen, ['start', 'ref1'])
            P.STATE_DIR, P._x_token = None, None


if __name__ == '__main__':
    unittest.main()


class RewriteMapTests(unittest.TestCase):
    """After a history rewrite, approval finds the pull request through distribution/history-rewrite-map.tsv."""

    def setUp(self):
        import publish
        self.publish = publish

    class Resp:
        def __init__(self, data): self.data = data
        def raise_for_status(self): pass
        def json(self): return self.data

    def approve(self, root, sha, pr_data):
        def get(url, **kw):
            return self.Resp([] if '/commits/' in url else pr_data)
        run = mock.Mock(return_value=mock.Mock(stdout=sha + '\n'))
        env = {'DISTRIBUTION_APPROVERS': 'founder', 'GITHUB_REPOSITORY': 'o/r', 'GITHUB_TOKEN': 't'}
        with mock.patch.object(q, 'ROOT', root), mock.patch.dict(os.environ, env, clear=True), \
             mock.patch('requests.get', get), mock.patch.object(self.publish.subprocess, 'run', run):
            return self.publish.approval(os.path.join(root, 'distribution', 'queue', 'x'))

    def test_map(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, 'distribution'))
            with open(os.path.join(root, 'distribution', 'history-rewrite-map.tsv'), 'w') as f:
                f.write('# new commit\tpull request\nabc123\t42\n')
            self.assertEqual(self.publish.rewrite_pr('abc123', root), 42)
            self.assertIsNone(self.publish.rewrite_pr('def456', root))
            merged = {'base': {'ref': 'main'}, 'merged_at': '2026-12-01', 'merged_by': {'login': 'Founder'}}
            ok, why = self.approve(root, 'abc123', merged)
            self.assertTrue(ok, why)
            self.assertIn('#42', why)
            ok, _ = self.approve(root, 'def456', merged)              # not in the map: pushed straight to main
            self.assertFalse(ok)
            ok, _ = self.approve(root, 'abc123', {**merged, 'merged_at': None})
            self.assertFalse(ok)
            ok, _ = self.approve(root, 'abc123', {**merged, 'merged_by': {'login': 'someone'}})
            self.assertFalse(ok)

    def test_no_map(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertIsNone(self.publish.rewrite_pr('abc123', root))


class MediaDataTests(unittest.TestCase):
    """Founder, Dec 19, 2026 (audit item 6): video slides and Shorts scripts live outside the signed package."""
    def test_move_round_trips_and_readers_see_the_same_data(self):
        st = {'id': 'T', 'slug': 'media-test', 'date': '2026-12-21',
              'video': {'slides': [{'chart': 'a.svg', 'caption': 'A "quoted" line, with $50.', 'optional': True}]},
              'shorts': [{'angle': 'finding', 'lines': ['One.', 'Two: "three".']}]}
        with tempfile.TemporaryDirectory() as d:
            saved = q.MEDIA_DIR; q.MEDIA_DIR = os.path.join(d, 'media')
            try:
                sd = os.path.join(d, 'studies', 'media-test'); os.makedirs(sd)
                open(os.path.join(sd, 'study.json'), 'w').write(json.dumps(st, indent=1, ensure_ascii=False) + '\n')
                self.assertEqual(len(q.move_media(sd)), 2)
                left = json.load(open(os.path.join(sd, 'study.json')))
                self.assertNotIn('video', left); self.assertNotIn('shorts', left)
                self.assertEqual(q.with_media(left), st)
                self.assertEqual(q.move_media(sd), [])   # nothing left to move
            finally:
                q.MEDIA_DIR = saved

    def test_a_block_in_both_places_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            saved = q.MEDIA_DIR; q.MEDIA_DIR = d
            try:
                open(os.path.join(d, 'both.toml'), 'w').write('[[shorts]]\nangle = "finding"\nlines = ["One."]\n')
                with self.assertRaises(SystemExit): q.with_media({'slug': 'both', 'shorts': []})
                self.assertEqual(q.with_media({'slug': 'both', 'video': {'slides': []}})['video'], {'slides': []})
                open(os.path.join(d, 'bad.toml'), 'w').write('[video\n')
                with self.assertRaises(SystemExit): q.with_media({'slug': 'bad'})
            finally:
                q.MEDIA_DIR = saved

    def test_without_a_media_file_study_json_is_read(self):
        st = {'slug': 'no-such-study-media', 'video': {'slides': []}}
        self.assertIs(q.with_media(st), st)

    def test_narrated_post_text_reads_the_hand_set_post_or_falls_back(self):
        import package
        with tempfile.TemporaryDirectory() as d:
            saved = q.MEDIA_DIR; q.MEDIA_DIR = d
            try:
                open(os.path.join(d, 'hand.toml'), 'w').write('[narrated]\npost = "  Set by hand.  "\n')
                self.assertEqual(package.narrated_post_text({'slug': 'hand'}, {}), 'Set by hand.')
                open(os.path.join(d, 'none.toml'), 'w').write('[narrated]\ndescription = "Only a description."\n')
                with mock.patch.object(package, 'standalone', return_value='From the page.'):
                    self.assertEqual(package.narrated_post_text({'slug': 'none'}, {}), 'From the page.')
                    self.assertEqual(package.narrated_post_text({'slug': 'absent'}, {}), 'From the page.')
            finally:
                q.MEDIA_DIR = saved

def test_launch_early_only_for_launch_posts_in_window_with_live_page(monkeypatch=None):
    import datetime as dt, publish
    class P:
        def __init__(s, slot, hrs, src='https://x.test/a/'):
            s.labels = {'slot': slot} if slot else {}
            s.scheduled = NOW + dt.timedelta(hours=hrs)
            s.data = {'source': src}
    NOW = dt.datetime(2026, 12, 28, 13, 40, tzinfo=dt.timezone.utc)
    orig = publish.page_live
    try:
        publish.page_live = lambda url: True
        assert publish.launch_early(P('launch', 1), NOW)            # page live, inside the window
        assert not publish.launch_early(P('launch', 5), NOW)        # too early
        assert not publish.launch_early(P('follow-up', 1), NOW)     # only launch threads
        assert not publish.launch_early(P('launch', -1), NOW)       # already due, normal path
        publish.page_live = lambda url: False
        assert not publish.launch_early(P('launch', 1), NOW)        # page not live yet
    finally:
        publish.page_live = orig
