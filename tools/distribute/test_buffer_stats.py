"""Buffer numbers for TikTok/Instagram/Threads/Facebook and the weekly recommendations (founder, Dec 29, 2026)."""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buffer_stats, improve, metrics


def rec(pl, i, days=0, labels=None, kind='study', hour=14, **counts):
    when = dt.datetime(2026, 12, 1, hour, tzinfo=dt.timezone.utc) + dt.timedelta(days=days)
    r = {'post': f'p{i}', 'platform': pl, 'ids': [f'id{i}'], 'urls': [], 'labels': labels or {}, 'kind': kind, 'scheduled': when}
    if counts:
        r['counts'] = counts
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


if __name__ == '__main__':
    unittest.main()
