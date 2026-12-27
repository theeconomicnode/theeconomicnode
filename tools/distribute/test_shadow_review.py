#!/usr/bin/env python3
"""Tests of the two-week Claude reviewer test (shadow_review.py). Run: python3 -m unittest tools/distribute/test_shadow_review.py"""
import datetime as dt, json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shadow_review as S


def pair(pid, out_sev, claude_sev, cost=0.05):
    f = lambda sev: [{'id': 'F1', 'severity': sev, 'problem': f'{sev} problem'}] if sev else []
    return {'post': pid, 'post_sha256': 'a' * 64,
            'outside': {'model': 'outside-model', 'cost_usd': cost, 'findings': f(out_sev)},
            'claude': {'model': 'claude-sonnet-5-6', 'request_chars': 40000, 'answer_chars': 400, 'findings': f(claude_sev)}}


class ShadowReview(unittest.TestCase):
    def test_record_saves_a_pair_and_skips_a_broken_answer(self):
        with tempfile.TemporaryDirectory() as d:
            store, work = os.path.join(d, 's'), os.path.join(d, 'w'); os.makedirs(work)
            man = [{'post': 'p1', 'post_sha256': 'b' * 64, 'request_chars': 100, 'outside': {'findings': []}},
                   {'post': 'p2', 'post_sha256': 'c' * 64, 'request_chars': 100, 'outside': {'findings': []}}]
            json.dump(man, open(os.path.join(work, 'manifest.json'), 'w'))
            json.dump({'verdict': 'ok', 'findings': [{'severity': 'Critical', 'problem': 'x'}]}, open(os.path.join(work, 'p1.answer.json'), 'w'))
            open(os.path.join(work, 'p2.answer.json'), 'w').write('not json')
            self.assertEqual(S.record(store, work, 'claude-sonnet-5-6', today=dt.date(2026, 12, 27)), 1)
            rec = json.load(open(S.pair_path(store, 'p1', 'b' * 64)))
            self.assertEqual(rec['claude']['findings'][0]['severity'], 'critical')
            self.assertFalse(os.path.exists(S.pair_path(store, 'p2', 'c' * 64)))
            json.dump({'error': 'no'}, open(os.path.join(work, 'p2.answer.json'), 'w'))   # another shape is not a pass
            self.assertEqual(S.record(store, work, 'claude-sonnet-5-6'), 1)
            self.assertFalse(os.path.exists(S.pair_path(store, 'p2', 'c' * 64)))

    def test_report_counts_agreement_and_lists_one_sided_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'pairs'))
            for i, (o, c) in enumerate([('critical', 'critical'), ('critical', 'major'), (None, 'critical'), ('minor', None)]):
                json.dump(pair(f'p{i}', o, c), open(os.path.join(d, 'pairs', f'p{i}.aaaaaaaa.json'), 'w'))
            r = S.report(d)
            self.assertIn('| Outside reviewer blocks | 1 | 1 |', r)
            self.assertIn('| Outside reviewer passes | 1 | 1 |', r)
            self.assertIn('- p1: critical problem', r)
            self.assertIn('about $0.050 a review', r)

    def test_nothing_is_exported_after_the_end_date(self):
        with tempfile.TemporaryDirectory() as d:
            work = os.path.join(d, 'w'); os.makedirs(work)
            open(os.path.join(work, 'manifest.json'), 'w').write('[{"post": "kept"}]')
            self.assertEqual(S.export(os.path.join(d, 's'), work, today=S.END + dt.timedelta(days=1)), [])
            self.assertIn('kept', open(os.path.join(work, 'manifest.json')).read())   # the last days' answers can still be recorded

    def test_the_test_never_gates_a_post(self):
        root = os.path.dirname(os.path.abspath(__file__))
        for f in ('check.py', 'publish.py', 'postqueue.py'):
            self.assertNotIn('shadow_review', open(os.path.join(root, f), encoding='utf-8').read())


if __name__ == '__main__':
    unittest.main()
