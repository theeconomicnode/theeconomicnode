"""Buffer numbers for TikTok/Instagram/Threads/Facebook and the weekly recommendations (founder, Dec 29, 2026)."""
import datetime as dt, os, sys, unittest, unittest.mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buffer_stats, improve, metrics


def rec(pl, i, days=0, labels=None, kind='study', hour=14, **counts):
    when = dt.datetime(2026, 12, 1, hour, tzinfo=dt.timezone.utc) + dt.timedelta(days=days)
    r = {'post': f'p{i}', 'platform': pl, 'ids': [f'id{i}'], 'urls': [], 'labels': labels or {}, 'kind': kind, 'scheduled': when}
    if counts:
        r['counts'] = r['week1'] = counts
    return r


class BufferNumbers(unittest.TestCase):
    def test_query_has_one_alias_per_post(self):
        q = buffer_stats.query_for(['a', 'b'])
        self.assertIn('p0: post(input: { id: "a" })', q)
        self.assertIn('p1: post(input: { id: "b" })', q)

    def test_collect_maps_metrics_and_flags_missing(self):
        recs = [rec('instagram', 1), rec('tiktok', 2), rec('threads', 3), rec('bluesky', 4)]

        def gql(q):
            return {'data': {'p0': {'metrics': [{'type': 'reactions', 'value': 5}, {'type': 'reach', 'value': 90},
                                                {'type': 'views', 'value': 120}, {'type': 'saves', 'value': 2}],
                                    'metricsUpdatedAt': 'x'},
                             'p1': {'metrics': [{'type': 'averageTimeWatched', 'value': 7.5}], 'metricsUpdatedAt': 'x'},
                             'p2': {'metrics': None, 'metricsUpdatedAt': None}}}
        buffer_stats.collect(recs, gql=gql)
        self.assertEqual(recs[0]['counts'], {'likes': 5})
        self.assertEqual(recs[1]['buf']['metrics']['averageTimeWatched'], 7.5)
        self.assertNotIn('counts', recs[2])
        self.assertNotIn('buf', recs[3])
        text = '\n'.join(buffer_stats.section(recs))
        self.assertIn('| instagram |', text)
        self.assertIn('| 7.5 |', text)

    def test_double_counts_zeros_and_watch_only(self):
        recs = [rec('facebook', 1), rec('instagram', 2), rec('tiktok', 3)]
        gql = lambda q: {'data': {'p0': {'metrics': [{'type': 'reactions', 'value': 10}, {'type': 'likes', 'value': 10}]},
                                  'p1': {'metrics': [{'type': 'reach', 'value': 0}, {'type': 'saves', 'value': 0}]},
                                  'p2': {'metrics': [{'type': 'averageTimeWatched', 'value': 7}]}}}
        out = buffer_stats.collect(recs, gql=gql)
        self.assertEqual(recs[0]['counts'], {'likes': 10})
        self.assertNotIn('counts', recs[1])
        self.assertNotIn('counts', recs[2])
        self.assertTrue(recs[1]['buf']['unreported'])
        self.assertTrue(any('every number 0' in n for n in out['notes']))

    def test_accepted_is_not_delivered(self):
        import json, tempfile
        recs = [rec('instagram', 1), rec('threads', 2), rec('tiktok', 3), rec('tiktok', 4), rec('threads', 5, days=30)]
        gql = lambda q: {'data': {'p0': {'status': 'sent', 'externalLink': 'https://i/1'}, 'p1': {'status': 'error', 'error': {'message': 'token expired'}},
                                  'p2': None, 'p3': {'status': 'sending'}, 'p4': {'status': 'sending'}}}
        self.assertIn('status sentAt externalLink error { message }', buffer_stats.query_for(['a']))
        now = dt.datetime(2026, 12, 31, 14, 30, tzinfo=dt.timezone.utc)
        with tempfile.TemporaryDirectory() as d:
            f = lambda r: os.path.join(d, 'posts', r['post'], r['platform'] + '.json')
            for r in recs:
                os.makedirs(os.path.dirname(f(r)))
                with open(f(r), 'w') as fh: json.dump({'status': 'posted', 'ids': r['ids']}, fh)
            load = lambda r: json.load(open(f(r)))
            buffer_stats.collect(recs, gql=gql)
            bad = buffer_stats.save_delivery(recs, d, now)
            self.assertEqual([r['post'] for r in bad], ['p2', 'p4'])      # p5 went out minutes ago: still on its way
            self.assertEqual([load(r).get('delivery', {}).get('state') for r in recs], ['delivered', 'failed', 'unknown', 'waiting', None])
            self.assertTrue(all(load(r)['status'] == 'posted' for r in recs))      # nothing is ever queued again
            first = load(recs[1])['delivery']['since']
            buffer_stats.save_delivery(recs, d, now + dt.timedelta(days=7))
            self.assertEqual(load(recs[1])['delivery']['since'], first)
            buffer_stats.collect(recs[:1], gql=lambda q: {'data': {'p0': None}})      # Buffer dropped the post later
            buffer_stats.save_delivery(recs[:1], d, now + dt.timedelta(days=99))
            self.assertEqual(load(recs[0])['delivery']['state'], 'delivered')
            buffer_stats.collect(recs[3:4], gql=lambda q: {'data': {'p0': None}})
            buffer_stats.save_delivery(recs[3:4], d, now + dt.timedelta(days=99))
            self.assertEqual(load(recs[3])['delivery']['state'], 'waiting')      # never quietly cleared
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'monitor'))
            import daily_audit
            items = daily_audit.check_delivery(d, now)
            self.assertEqual(len(items), 3); self.assertIn("token expired", items[0])
            self.assertEqual(daily_audit.check_delivery(d, now + dt.timedelta(days=9)), [i for i in items if 'p5' in i])
        text = '\n'.join(buffer_stats.section(recs))
        self.assertIn('NOT DELIVERED: p2 on threads (token expired)', text)

    def test_failure_is_a_note_not_a_crash(self):
        def boom(q):
            raise RuntimeError('401')
        recs = [rec('instagram', 1)]
        out = buffer_stats.collect(recs, gql=boom)
        self.assertIn('could not be read', out['notes'][0])
        self.assertEqual((out['failed'], out['asked']), (1, 1))
        self.assertNotIn('counts', recs[0])

    def test_not_connected(self):
        self.assertFalse(buffer_stats.configured({}))
        self.assertIn('Not connected', '\n'.join(buffer_stats.section([], connected=False)))
        self.assertIn('Not connected', metrics.report([], '2026-12-29', None, None))


class Recommendations(unittest.TestCase):
    def test_small_numbers_are_noise(self):
        recs = [rec('bluesky', i, days=i, labels={'format': 'thread' if i % 2 else 'single'}, likes=i) for i in range(6)]
        text = '\n'.join(improve.recommendations(recs))
        self.assertIn('None this week', text)
        self.assertIn('Fewer than 8 posts: noise', text)

    def test_clear_gap_with_enough_posts_is_recommended(self):
        recs = ([rec('bluesky', i, days=i, labels={'format': 'chart-card'}, likes=6) for i in range(9)] +
                [rec('bluesky', 20 + i, days=i, labels={'format': 'single'}, likes=1) for i in range(9)])
        text = '\n'.join(improve.recommendations(recs))
        self.assertIn('"chart-card" posts got a median of 6', text)
        self.assertIn('use chart-card more often on bluesky', text)

    def test_three_against_two_is_luck(self):
        a = [rec('bluesky', i, days=i, labels={'hook': 'question'}, likes=3 if i % 3 else 1) for i in range(9)]
        b = [rec('bluesky', 20 + i, days=i, labels={'hook': 'number'}, likes=2 if i % 3 else 1) for i in range(9)]
        self.assertIn('None this week', '\n'.join(improve.recommendations(a + b)))

    def test_small_gap_is_left_out(self):
        recs = ([rec('x', i, days=i, labels={'hook': 'number'}, likes=5) for i in range(9)] +
                [rec('x', 20 + i, days=i, labels={'hook': 'question'}, likes=4) for i in range(9)])
        self.assertIn('None this week', '\n'.join(improve.recommendations(recs)))

    def test_video_opening_lines(self):
        yt = [{**rec('youtube', i), 'yt': {'retention': {'0.5': 0.4}, 'half_left_at': 0.3, 'length_s': 40}} for i in range(8)]
        text = '\n'.join(improve.video_lines(yt))
        self.assertIn('lost half its viewers by 12 seconds', text)
        tt = [{**rec('tiktok', i), 'buf': {'metrics': {'averageTimeWatched': 6}}} for i in range(3)]
        self.assertIn('noise', '\n'.join(improve.video_lines(tt)))

    def test_report_includes_the_sections(self):
        recs = [rec('bluesky', 1, likes=2)]
        text = metrics.report(recs, '2026-12-29', None, None, {'notes': []})
        self.assertIn('## Recommendations', text)
        self.assertIn('## TikTok, Instagram, Threads, Facebook', text)


class XOnce(unittest.TestCase):
    def test_each_post_is_read_once_after_seven_days(self):
        import json, tempfile
        now = dt.datetime(2026, 12, 29, tzinfo=dt.timezone.utc)
        old, new = rec('x', 1, days=0), rec('x', 2, days=27)        # sent Dec 1 and Dec 28
        calls = []

        def fetch(ids):
            calls.append(ids)
            return {'data': [{'public_metrics': {'like_count': 3, 'retweet_count': 1, 'reply_count': 0, 'quote_count': 0,
                                                 'impression_count': 100}}]}
        with tempfile.TemporaryDirectory() as d:
            metrics.P.STATE_DIR = d
            metrics.x([old, new], now=now, fetch=fetch)
            self.assertEqual(calls, [['id1']])                      # the young post waits
            self.assertEqual(old['counts']['impressions'], 100)
            self.assertNotIn('counts', new)
            again = rec('x', 1, days=0)
            metrics.x([again], now=now, fetch=fetch)                # next week: from the file, no new read
            self.assertEqual(len(calls), 1)
            self.assertEqual(again['counts']['likes'], 3)
            self.assertTrue(os.path.exists(os.path.join(d, 'metrics', 'x-final.json')))


class FairComparison(unittest.TestCase):
    """Outside loops audit SL-01 (founder, Dec 30, 2026)."""
    def state(self, d, snaps):
        import json
        os.makedirs(os.path.join(d, 'metrics'))
        for day, rows in snaps.items():
            json.dump([{'platform': pl, 'ids': [i], 'counts': c} for pl, i, c in rows], open(os.path.join(d, 'metrics', day + '.json'), 'w'))

    def test_missing_is_not_zero_and_age_is_matched(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.state(d, {'2026-12-09': [('bluesky', 'id1', {'likes': 2})], '2026-12-16': [('bluesky', 'id1', {'likes': 50})]})
            old, empty, gone, late, young = (rec('bluesky', i, days=x, likes=90) for i, x in ((1, 0), (2, 0), (3, 0), (4, 0), (5, 28)))
            empty['counts'], gone['removed'] = {}, True
            for r in (old, empty, gone, late, young):
                r['sent'] = r['scheduled']
            metrics.prepare([old, empty, gone, late, young], d, dt.date(2026, 12, 30))
            self.assertEqual(old['week1'], {'likes': 2})            # the first report at 7 to 14 days, not the latest total
            self.assertNotIn('counts', empty)
            self.assertNotIn('counts', gone)
            for r in (empty, gone, late, young):
                self.assertNotIn('week1', r)
            text = '\n'.join(metrics.scorecard([old, empty, gone, late, young]))
            self.assertIn('| bluesky | 5 | 1 | 1 | 1 |', text)
            self.assertIn('| bluesky | before | 1 (too few) | 2 |', text)

    def test_arms_stay_inside_their_experiment(self):
        g = improve.group_labels
        self.assertNotEqual(g({'experiment': 'one', 'arm': 'A'}), g({'experiment': 'two', 'arm': 'A'}))
        self.assertEqual(g({'arm': 'A', 'hook': 'number'}), [('hook', 'number')])

    def test_an_empty_x_answer_is_not_kept_as_a_reading(self):
        import tempfile
        now = dt.datetime(2026, 12, 29, tzinfo=dt.timezone.utc)
        calls = []
        with tempfile.TemporaryDirectory() as d:
            metrics.P.STATE_DIR = d
            for _ in range(2):
                metrics.x([rec('x', 1)], now=now, fetch=lambda ids: calls.append(ids) or {})
        self.assertEqual(len(calls), 2)

    def test_a_silent_nostr_relay_is_not_zero(self):
        async def silent(url, ids):
            return None

        async def quiet(url, ids):
            return {}
        with unittest.mock.patch.object(metrics.P, 'nostr_relays', lambda: ['a', 'b']):
            for answer, want in ((silent, None), (quiet, {'likes': 0, 'reposts': 0, 'replies': 0})):
                r = {**rec('nostr', 1), 'ids': ['a' * 64]}
                with unittest.mock.patch.object(metrics, '_nostr_query', answer):
                    metrics.nostr([r])
                self.assertEqual(r.get('counts'), want)

    def test_a_late_x_post_waits_until_it_is_a_week_old(self):
        import tempfile
        r = rec('x', 1)
        r['sent'] = r['scheduled'] + dt.timedelta(days=4)
        with tempfile.TemporaryDirectory() as d:
            metrics.P.STATE_DIR = d
            metrics.x([r], now=r['scheduled'] + dt.timedelta(days=8), fetch=lambda ids: self.fail('read too early'))

    def test_deleted_post_is_never_offered_again(self):
        import reshare
        snap = [{'post': 'p', 'platform': 'nostr', 'scheduled': '2026-12-01T14:00:00+00:00', 'counts': {'likes': 9}}]
        with unittest.mock.patch.object(reshare, 'origin', lambda p, b: ('s', 'announcement')):
            day = dt.date(2027, 2, 10)
            self.assertEqual(len(reshare.candidates(snap, [], day)), 1)
            self.assertEqual(reshare.candidates(snap, [], day, gone={'p'}), [])


class CrossPlatform(unittest.TestCase):
    def test_pattern_on_two_platforms_is_offered_for_x(self):
        recs = []
        for pl in ('bluesky', 'instagram'):
            recs += [rec(pl, i, days=i, labels={'format': 'chart-card'}, likes=9) for i in range(9)]
            recs += [rec(pl, 50 + i, days=i, labels={'format': 'single'}, likes=1) for i in range(9)]
        text = '\n'.join(improve.recommendations(recs))
        self.assertIn('Holds on 2 platforms (bluesky, instagram), format', text)
        self.assertIn('test it on X', text)

    def test_pattern_on_one_platform_is_not(self):
        recs = ([rec('bluesky', i, days=i, labels={'format': 'chart-card'}, likes=9) for i in range(9)] +
                [rec('bluesky', 50 + i, days=i, labels={'format': 'single'}, likes=1) for i in range(9)])
        self.assertNotIn('Holds on', '\n'.join(improve.recommendations(recs)))


if __name__ == '__main__':
    unittest.main()
