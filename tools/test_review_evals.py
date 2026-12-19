#!/usr/bin/env python3
"""Tests for tools/review_evals.py scoring and tools/review_models.py (no network)."""
import json, os, shutil, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_evals as E, review_models as RM


def res(content, tokens=(1000, 100)):
    return {'response': {'status_code': 200, 'body': {'choices': [{'message': {'content': json.dumps(content)}}],
                                                      'usage': {'prompt_tokens': tokens[0], 'completion_tokens': tokens[1]}}}}


class Scoring(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, 'posts', 'sources'))
        os.makedirs(os.path.join(self.d, 'translations'))
        open(os.path.join(self.d, 'posts', 'sources', 'abc.txt'), 'w').write('page')
        with open(os.path.join(self.d, 'posts', 'cases.jsonl'), 'w') as f:
            for cid, post, label in (('b1', 'p1', 'block'), ('b2', 'p2', 'block'), ('g1', 'p3', 'pass'), ('g2', 'p4', 'pass')):
                f.write(json.dumps({'id': cid, 'post': post, 'label': label, 'post_text': 'x', 'source': 'abc'}) + '\n')
        with open(os.path.join(self.d, 'translations', 'cases.jsonl'), 'w') as f:
            f.write(json.dumps({'id': 't1', 'user': 'u', 'gold_segments': [5, 20], 'clean_segments': [1, 2, 30, 31]}) + '\n')

    def tearDown(self):
        shutil.rmtree(self.d)

    def run_arms(self, answers):
        arms = [{'job': 'posts', 'arm': n, 'model': 'gpt-6.2-sol', 'effort': 'high', 'prompt_sha256': 'x'} for n in answers] + \
               [{'job': 'translations', 'arm': n, 'model': 'gpt-6.2-sol', 'effort': 'high', 'prompt_sha256': 'x'} for n in answers]
        _, preq = E.requests_for('posts', self.d)
        items, results = [], {}
        for n, (pa, ta) in answers.items():
            for key, _, ids in preq:
                items.append({'id': f'{n}|{key}', 'job': 'posts', 'arm': n, 'cases': ids})
                if pa is not None:
                    results[f'{n}|{key}'] = res(pa)
            items.append({'id': f'{n}|t1', 'job': 'translations', 'arm': n, 'cases': ['t1']})
            results[f'{n}|t1'] = res(ta)
        return E.score(arms, items, results, self.d)

    def test_pass_and_fail(self):
        crit = {'severity': 'critical', 'problem': 'p'}
        base_posts = {'posts': [{'post': 'p1', 'findings': [crit]}, {'post': 'p2', 'findings': []},
                                {'post': 'p3', 'findings': []}, {'post': 'p4', 'findings': []}]}
        good_posts = {'posts': [{'post': p, 'findings': [crit] if p in ('p1', 'p2') else []} for p in ('p1', 'p2', 'p3', 'p4')]}
        weak_posts = {'posts': [{'post': p, 'findings': []} for p in ('p1', 'p2', 'p3', 'p4')]}
        base_tr = {'findings': [{'severity': 'major', 'segment': 6}]}                   # catches 5 (within 2), misses 20
        good_tr = {'findings': [{'severity': 'critical', 'segment': 5}, {'severity': 'major', 'segment': 21}]}
        noisy_tr = {'findings': [{'severity': 'major', 'segment': s} for s in (5, 20, 1, 2, 30)]}
        per = self.run_arms({'baseline': (base_posts, base_tr), 'candidate:a': (good_posts, good_tr),
                             'candidate:b': (weak_posts, noisy_tr), 'candidate:c': (None, good_tr)})
        self.assertEqual(per['baseline|posts']['recall'], 0.5)
        self.assertEqual(per['candidate:a|posts']['verdict'], 'PASS')
        self.assertEqual(per['candidate:a|translations']['recall'], 1.0)
        self.assertEqual(per['candidate:a|translations']['verdict'], 'PASS')
        self.assertEqual(per['candidate:b|posts']['verdict'], 'FAIL')            # recall 0 < 0.5
        self.assertEqual(per['candidate:b|translations']['false_rate'], 0.75)    # 3 of 4 clean segments flagged
        self.assertEqual(per['candidate:b|translations']['verdict'], 'FAIL')
        self.assertEqual(per['candidate:c|posts']['unusable'], 4)
        self.assertEqual(per['candidate:c|posts']['verdict'], 'FAIL')


class Invalid(Scoring):
    def test_no_results_never_pass(self):
        arms = [{'job': 'translations', 'arm': n, 'model': 'm', 'effort': 'high', 'prompt_sha256': 'x'} for n in ('baseline', 'candidate:a')]
        items = [{'id': f'{n}|t1', 'job': 'translations', 'arm': n, 'cases': ['t1']} for n in ('baseline', 'candidate:a')]
        per = E.score(arms, items, {}, self.d)
        self.assertEqual(per['candidate:a|translations']['verdict'], 'INVALID')


class Routing(unittest.TestCase):
    def test_routes_and_check(self):
        for job in ('posts', 'translations'):
            r = RM.route(job)
            self.assertIn(r['model'], RM.PRICES)
            self.assertEqual(len(RM.prompt_sha(job)), 64)
        self.assertEqual(RM.problems(), [])


if __name__ == '__main__':
    unittest.main()


class CandidatePrompt(unittest.TestCase):
    """A branch that adds a file to a reviewer's prompt is evaluated and hashed with it (Dec 19, 2026)."""
    def test_reads_the_candidates_prompt_list(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with tempfile.TemporaryDirectory() as d:
            for rel in ['tools/review_models.py', 'tools/distribute/brief-posts.md', 'distribution/VOICE.md',
                        'distribution/WRITING-STANDARD.md']:
                os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
                shutil.copy(os.path.join(root, rel), os.path.join(d, rel))
            self.assertEqual(E.prompt_sha('posts', d), RM.prompt_sha('posts', root))
            f = os.path.join(d, 'tools/review_models.py')
            import re
            for files, want in ((["'tools/distribute/brief-posts.md'", "'distribution/VOICE.md'"], False),
                                (["'tools/distribute/brief-posts.md'", "'distribution/VOICE.md'", "'distribution/WRITING-STANDARD.md'"], True)):
                src = re.sub(r"'posts': \[[^\]]*\]", "'posts': [" + ', '.join(files) + "]", open(f).read(), count=1)
                open(f, 'w').write(src)
                self.assertEqual('HOUSE WRITING STANDARD' in E.system_prompt('posts', d), want)
                self.assertEqual(E.prompt_sha('posts', d) == RM.prompt_sha('posts', root), want == ('distribution/WRITING-STANDARD.md' in RM.PROMPTS['posts']))
