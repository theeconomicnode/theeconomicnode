#!/usr/bin/env python3
"""Tests for tools/review_evals.py scoring and tools/review_models.py (no network)."""
import json, os, shutil, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import review_catches as C, review_evals as E, review_models as RM

IDENT = {'set': 'v1', 'set_sha256': 'h', 'scoring': RM.SCORING}


def res(content, tokens=(1000, 100)):
    return {'response': {'status_code': 200, 'body': {'choices': [{'message': {'content': json.dumps(content)}}],
                                                      'usage': {'prompt_tokens': tokens[0], 'completion_tokens': tokens[1]}}}}


class Scoring(unittest.TestCase):
    def setUp(self):
        self.sets = tempfile.mkdtemp()
        self.d = os.path.join(self.sets, 'v1')
        os.makedirs(os.path.join(self.d, 'posts', 'sources'))
        os.makedirs(os.path.join(self.d, 'translations'))
        open(os.path.join(self.d, 'posts', 'sources', 'abc.txt'), 'w').write('page')
        with open(os.path.join(self.d, 'posts', 'cases.jsonl'), 'w') as f:
            for cid, post, label in (('b1', 'p1', 'block'), ('b2', 'p2', 'block'), ('g1', 'p3', 'pass'), ('g2', 'p4', 'pass')):
                f.write(json.dumps({'id': cid, 'post': post, 'label': label, 'post_text': 'x', 'source': 'abc'}) + '\n')
        with open(os.path.join(self.d, 'translations', 'cases.jsonl'), 'w') as f:
            f.write(json.dumps({'id': 't1', 'user': 'u', 'gold_segments': [5, 20], 'clean_segments': [1, 2, 30, 31]}) + '\n')

    def tearDown(self):
        shutil.rmtree(self.sets)

    def run_arms(self, answers):
        arms = [{'job': 'posts', 'arm': n, 'model': 'gpt-6.2-sol', 'effort': 'high', 'prompt_sha256': 'x', **IDENT} for n in answers] + \
               [{'job': 'translations', 'arm': n, 'model': 'gpt-6.2-sol', 'effort': 'high', 'prompt_sha256': 'x', **IDENT} for n in answers]
        _, preq = E.requests_for('posts', self.d)
        items, results = [], {}
        for n, (pa, ta) in answers.items():
            for key, _, ids in preq:
                items.append({'id': f'{n}|{key}', 'job': 'posts', 'arm': n, 'cases': ids})
                if pa is not None:
                    results[f'{n}|{key}'] = res(pa)
            items.append({'id': f'{n}|t1', 'job': 'translations', 'arm': n, 'cases': ['t1']})
            results[f'{n}|t1'] = res(ta)
        return E.score(arms, items, results, self.sets)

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
        arms = [{'job': 'translations', 'arm': n, 'model': 'm', 'effort': 'high', 'prompt_sha256': 'x', **IDENT} for n in ('baseline', 'candidate:a')]
        items = [{'id': f'{n}|t1', 'job': 'translations', 'arm': n, 'cases': ['t1']} for n in ('baseline', 'candidate:a')]
        per = E.score(arms, items, {}, self.sets)
        self.assertEqual(per['candidate:a|translations']['verdict'], 'INVALID')


class Routing(unittest.TestCase):
    def test_routes_and_check(self):
        for job in ('posts', 'translations'):
            r = RM.route(job)
            self.assertIn(r['model'], RM.PRICES)
            self.assertEqual(len(RM.prompt_sha(job)), 64)
        self.assertEqual(RM.problems(), [])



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


class BaselineReuse(unittest.TestCase):
    """Dec 20, 2026: a baseline that earlier runs already scored is not sent again; --job auto skips unchanged jobs."""
    def arm(self):
        return {'job': 'posts', 'arm': 'baseline', 'model': 'gpt-6.2-sol', 'effort': 'high', 'prompt_sha256': 'abc', **IDENT}

    def write(self, d, name, recall, sha='abc', cached=False, **ident):
        r = {'job': 'posts', 'arm': 'baseline', 'model': 'gpt-6.2-sol', 'effort': 'high', 'prompt_sha256': sha,
             'recall': recall, 'false_rate': 0.5, 'unusable': 0, **IDENT, **ident}
        if cached:
            r['cached_baseline'] = 2
        json.dump({'meta': {}, 'arms': [r]}, open(os.path.join(d, name), 'w'))

    def test_mean_of_matching_runs_only(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(E.cached_baseline(d, 'posts', self.arm()))
            self.write(d, '2026-12-17-a.json', 0.70)
            self.write(d, '2026-12-18-b.json', 0.80)
            self.write(d, '2026-12-18-c.json', 0.10, sha='other')          # another prompt: ignored
            self.write(d, '2026-12-18-d.json', 0.10, set='v2')        # another eval set: ignored
            self.write(d, '2026-12-19-e.json', 0.10, cached=True)          # itself a reuse: ignored
            c = E.cached_baseline(d, 'posts', self.arm())
            self.assertEqual(c['runs'], 2)
            self.assertAlmostEqual(c['recall'], 0.75)

    def test_cached_baseline_scores_without_requests(self):
        arms = [dict(self.arm(), cached={'recall': 0.75, 'false_rate': 0.5, 'unusable': 0, 'runs': 2}),
                {'job': 'posts', 'arm': 'candidate:x', 'model': 'gpt-6.1-terra', 'effort': 'high', 'prompt_sha256': 'abc', **IDENT}]
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'v1', 'posts', 'sources'))
            open(os.path.join(d, 'v1', 'posts', 'sources', 's.txt'), 'w').write('page')
            with open(os.path.join(d, 'v1', 'posts', 'cases.jsonl'), 'w') as f:
                f.write(json.dumps({'id': 'post-1', 'post': 'p1', 'label': 'block', 'post_text': 'x', 'source': 's'}) + '\n')
            crit = {'severity': 'critical', 'problem': 'p'}
            items = [{'id': 'c|0', 'job': 'posts', 'arm': 'candidate:x', 'cases': ['post-1']}]
            per = E.score(arms, items, {'c|0': res({'posts': [{'post': 'p1', 'findings': [crit]}]})}, d)
            self.assertEqual(per['baseline|posts']['recall'], 0.75)
            self.assertEqual(per['candidate:x|posts']['recall'], 1.0)
            self.assertEqual(per['candidate:x|posts']['verdict'], 'PASS')
            self.assertIn('earlier run', E.report(per, {'date': 'd', 'job': 'posts', 'set': 'v1', 'batch': 'b', 'ref': 'r'}))

    def test_auto_picks_only_changed_jobs(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(os.path.join(root, 'tools'), os.path.join(d, 'tools'))
            for rel in ['distribution/VOICE.md', 'distribution/WRITING-STANDARD.md']:
                os.makedirs(os.path.join(d, os.path.dirname(rel)), exist_ok=True)
                shutil.copy(os.path.join(root, rel), os.path.join(d, rel))
            os.makedirs(os.path.join(d, 'translations'), exist_ok=True)
            shutil.copy(os.path.join(root, 'translations/GLOSSARY.md'), os.path.join(d, 'translations/GLOSSARY.md'))
            self.assertEqual(E.changed_jobs(d), [])
            with open(os.path.join(d, 'tools/distribute/brief-posts.md'), 'a') as f:
                f.write('\nx\n')
            self.assertEqual(E.changed_jobs(d), ['posts'])


class BaselineReuseGuards(BaselineReuse):
    def test_unusable_runs_and_edited_sets_do_not_stand_in(self):
        with tempfile.TemporaryDirectory() as d:
            self.write(d, '2026-12-17-a.json', 0.70)
            f = os.path.join(d, '2026-12-17-a.json'); x = json.load(open(f)); x['arms'][0]['unusable'] = 2; json.dump(x, open(f, 'w'))
            self.assertIsNone(E.cached_baseline(d, 'posts', self.arm()))          # a run with unusable answers never stands in
            self.write(d, '2026-12-18-b.json', 0.80, set_sha256='old')
            self.write(d, '2026-12-18-c.json', 0.80, scoring=0)
            self.write(d, '2026-12-18-d.json', 0.80, set_sha256=None)                   # from before results carried an identity
            self.assertIsNone(E.cached_baseline(d, 'posts', self.arm()))

    def test_reference_or_model_runs_test_both_jobs(self):
        import argparse
        a = argparse.Namespace(job='auto', candidate_root=None, models='', effort='', sets='x', set=None, out=None, fresh_baseline=False)
        with mock.patch.object(E, 'set_sha', lambda job, d: E.registered_set(job, E.ROOT)['sha256']):
            self.assertEqual([x['job'] for x in E.plan(a) if x['arm'] == 'baseline'], ['posts', 'translations'])   # candidate = main itself


class Evidence(Scoring):
    """Dec 30, 2026: a pass counts only with a current, matching test record."""
    def routing(self, **ev):
        d = json.loads(json.dumps(RM.load()))
        d['jobs']['posts']['eval'].update(ev)
        return d

    def problems(self, d):
        with mock.patch.object(RM, 'load', lambda: d):
            return RM.problems()

    def test_missing_or_outdated_evidence_fails(self):
        self.assertEqual(self.problems(self.routing()), [])
        for ev in ({'set': 'v1'}, {'set_sha256': 'x'}, {'scoring': None}, {'verdict': 'FAIL'}):
            self.assertEqual(len(self.problems(self.routing(**ev))), 1, ev)
        for drop in ('eval', 'eval_set'):
            d = self.routing()
            del d['jobs']['posts'][drop]
            self.assertEqual(len(self.problems(d)), 1, drop)
        d = self.routing()
        del d['jobs']['posts']
        self.assertEqual(len(self.problems(d)), 1)

    def test_hash_covers_cases_and_sources_of_its_own_job(self):
        p, t = E.set_sha('posts', self.d), E.set_sha('translations', self.d)
        open(os.path.join(self.d, 'posts', 'sources', 'abc.txt'), 'a').write('!')
        self.assertNotEqual(E.set_sha('posts', self.d), p)
        self.assertEqual(E.set_sha('translations', self.d), t)
        os.remove(os.path.join(self.d, 'posts', 'cases.jsonl'))
        with self.assertRaises(OSError):
            E.set_sha('posts', self.d)

    def candidate(self, d, name='v1', sha=None):
        root = os.path.join(d, 'cand')
        shutil.copytree(os.path.join(E.ROOT, 'tools'), os.path.join(root, 'tools'), ignore=shutil.ignore_patterns('__pycache__'))
        f = os.path.join(root, 'tools', 'review_models.json')
        m = json.load(open(f))
        m['jobs']['posts']['eval_set'] = {'name': name, 'sha256': sha or E.set_sha('posts', self.d)}
        json.dump(m, open(f, 'w'))
        return root, f

    def args(self, root, **kw):
        import argparse
        return argparse.Namespace(**{'job': 'posts', 'candidate_root': root, 'models': '', 'effort': '', 'sets': self.sets,
                                     'set': None, 'out': None, 'fresh_baseline': False, **kw})

    def test_run_uses_the_registered_set_and_stops_on_an_edited_one(self):
        with tempfile.TemporaryDirectory() as d:
            root, _ = self.candidate(d)
            self.assertEqual({(a['set'], a['scoring']) for a in E.plan(self.args(root))}, {('v1', RM.SCORING)})
            self.assertIn('posts', E.changed_jobs(root))          # a new set needs a run
            open(os.path.join(self.d, 'posts', 'sources', 'abc.txt'), 'a').write('!')
            with self.assertRaises(SystemExit):
                E.plan(self.args(root))

    def test_only_the_current_set_is_recorded(self):
        row = {'job': 'posts', 'model': 'gpt-6.1-terra', 'effort': 'high', 'prompt_sha256': 'p', 'recall': 1.0, 'false_rate': 0.1}
        for name, want in (('v1', 1), ('v0', 0)):
            with tempfile.TemporaryDirectory() as d:
                root, f = self.candidate(d)
                i = {'set': name, 'set_sha256': E.set_sha('posts', self.d), 'scoring': RM.SCORING}
                per = {'baseline|posts': dict(row, arm='baseline', **i), 'c|posts': dict(row, arm='candidate:x', verdict='PASS', **i)}
                self.assertEqual(len(E.stamp(per, root, 'r.json', 'today')), want)
                self.assertEqual(json.load(open(f))['jobs']['posts']['eval'].get('date') == 'today', bool(want))
                if want:
                    self.assertEqual(json.load(open(f))['jobs']['posts']['eval']['set_sha256'], i['set_sha256'])

    def test_resume_stops_unless_the_set_is_what_was_sent(self):
        arm = {'job': 'posts', 'arm': 'baseline', 'model': 'm', 'effort': 'high', 'prompt_sha256': 'x', **IDENT}
        good = E.set_sha('posts', self.d)
        for change, reaches_wait in (({'set_sha256': good}, True), ({'set_sha256': 'old'}, False), ({'set_sha256': good, 'scoring': 0}, False),
                                     ({'set': None, 'set_sha256': None}, False)):
            p = os.path.join(self.sets, 'pending-x.json')
            json.dump({'batches': ['b12345678'], 'arms': [dict(arm, **change)], 'items': [], 'job': 'posts', 'ref': 'r', 'estimate_usd': 0}, open(p, 'w'))
            with mock.patch.object(E, 'wait', return_value=None) as w:
                rc = E.main(['--sets', self.sets, '--job', 'auto', '--resume', p])
            self.assertEqual((w.called, rc), (reaches_wait, 3 if reaches_wait else 1), change)
            self.assertTrue(os.path.exists(p))

    def test_scoring_change_raises_the_version(self):
        import hashlib, inspect
        src = E.MULTI + str((E.TOL, E.SLACK)) + ''.join(inspect.getsource(f) for f in (E.requests_for, E.flagged_segments, E.score))
        self.assertEqual((RM.SCORING, hashlib.sha256(src.encode()).hexdigest()[:12]), (1, 'b5108166f534'),
                         'The requests or the scoring changed. If a score could move, raise SCORING in tools/review_models.py '
                         '(older baselines then stop standing in). Then update the hash here.')


class Catches(Scoring):
    """A catch for a wrong reason stops counting."""
    def result(self):
        crit = lambda t: [{'severity': 'critical', 'problem': t}]
        posts = {'posts': [{'post': 'p1', 'findings': crit('real')}, {'post': 'p2', 'findings': crit('wrong')},
                           {'post': 'p3', 'findings': []}, {'post': 'p4', 'findings': []}]}
        base = json.loads(json.dumps(posts))
        tr = {'findings': [{'severity': 'major', 'segment': 6, 'problem': 'a'}, {'severity': 'critical', 'segment': 20, 'problem': 'b'}]}
        per = self.run_arms({'baseline': (base, tr), 'candidate:a': (posts, tr)})
        for r in per.values():
            r['set_sha256'] = E.set_sha(r['job'], self.d)
        self.assertEqual(per['candidate:a|posts']['verdict'], 'PASS')
        return {'meta': {}, 'arms': list(per.values())}

    def arm(self, d, job):
        return next(a for a in d['arms'] if a['job'] == job and a['arm'] != 'baseline')

    def test_wrong_reasons_fail_the_candidate(self):
        d = self.result()
        C.record(d, self.sets, ['candidate:a|b2', 'candidate:a|t1|5'])
        for job in ('posts', 'translations'):
            a = self.arm(d, job)
            self.assertEqual((a['catches']['recall'], a['verdict']), (0.5, 'FAIL'))

    def test_all_right_or_equally_wrong_keeps_the_pass(self):
        for wrong in ([], ['candidate:a|b2', 'baseline|b2']):
            d = self.result()
            C.record(d, self.sets, wrong)
            self.assertEqual(self.arm(d, 'posts')['verdict'], 'PASS')

    def test_unknown_id_stops(self):
        with self.assertRaises(SystemExit):
            C.record(self.result(), self.sets, ['candidate:a|g1'])

    def test_record_updates_the_matching_receipt(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'tools'))
            res = self.result()
            a, m = self.arm(res, 'posts'), RM.load()
            m['jobs']['posts']['eval'] = {**{k: a[k] for k in ('arm', 'model', 'effort', 'prompt_sha256', 'set_sha256')}, 'result': 'x/r.json', 'verdict': 'PASS'}
            f, r = os.path.join(d, 'tools', 'review_models.json'), os.path.join(d, 'r.json')
            json.dump(m, open(f, 'w')); json.dump(res, open(r, 'w'))
            C.main(['show', r, '--sets', self.sets])
            C.main(['record', r, '--sets', self.sets, '--root', d, '--wrong', 'candidate:a|b2'])
            now = json.load(open(f))['jobs']
            self.assertEqual((now['posts']['eval']['verdict'], now['posts']['eval']['catches']['wrong']), ('FAIL', 1))
            self.assertEqual(C.main(['record', r, '--sets', self.sets, '--root', d]), 0)      # a corrected record restores the pass
            self.assertEqual((json.load(open(f))['jobs']['posts']['eval']['verdict'], self.arm(json.load(open(r)), 'posts')['verdict']), ('PASS', 'PASS'))
            m['jobs']['posts']['eval']['arm'] = 'baseline'                                    # the reference is the recorded pass
            json.dump(m, open(f, 'w'))
            C.main(['record', r, '--sets', self.sets, '--root', d, '--wrong', 'candidate:a|b2'])
            self.assertEqual(json.load(open(f))['jobs']['posts']['eval']['verdict'], 'PASS')
            m['jobs']['posts']['eval']['result'] = 'x/other.json'
            json.dump(m, open(f, 'w'))
            before = open(r).read()
            self.assertEqual(C.main(['record', r, '--sets', self.sets, '--root', d]), 1)
            self.assertEqual(open(r).read(), before)
            self.assertEqual(now['translations'], RM.load()['jobs']['translations'])


if __name__ == '__main__':
    unittest.main()
