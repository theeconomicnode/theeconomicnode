import os, shutil, subprocess, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import automerge as A

REPO = 'theeconomicnode/theeconomicnode'


def pr(**kw):
    base = {'draft': False, 'labels': [], 'head': {'ref': 'claude/fill-dec20', 'repo': {'full_name': REPO}},
            'base': {'ref': 'main'}}
    base.update(kw)
    return base


class TestAutomerge(unittest.TestCase):
    def test_post_only(self):
        self.assertTrue(A.post_only([{'filename': 'distribution/queue/2026-12-20-x/post.toml'},
                                     {'filename': 'distribution/bank/x.toml'}]))
        self.assertFalse(A.post_only([{'filename': 'distribution/queue/a/post.toml'}, {'filename': 'studies/x/study.json'}]))
        self.assertFalse(A.post_only([{'filename': 'distribution/releases.toml'}]))
        self.assertFalse(A.post_only([{'filename': 'distribution/reviews/a/review.json'}]))   # reviews alone: nothing to merge
        self.assertFalse(A.post_only([]))
        self.assertFalse(A.post_only([{'filename': 'distribution/queue/a/post.toml', 'previous_filename': 'tools/x.py'}]))

    def test_eligible(self):
        self.assertTrue(A.eligible(pr(), REPO)[0])
        self.assertFalse(A.eligible(pr(draft=True), REPO)[0])
        self.assertFalse(A.eligible(pr(labels=[{'name': 'Hold'}]), REPO)[0])
        self.assertFalse(A.eligible(pr(head={'ref': 'feature', 'repo': {'full_name': REPO}}), REPO)[0])
        self.assertFalse(A.eligible(pr(head={'ref': 'claude/x', 'repo': None}), REPO)[0])
        self.assertFalse(A.eligible(pr(head={'ref': 'claude/x', 'repo': {'full_name': 'other/fork'}}), REPO)[0])
        self.assertFalse(A.eligible(pr(base={'ref': 'distribution-log'}), REPO)[0])

    def test_checks_state(self):
        self.assertTrue(A.checks_state([])[0])
        self.assertTrue(A.checks_state([{'name': 'check', 'status': 'completed', 'conclusion': 'success'},
                                        {'name': 'x', 'status': 'completed', 'conclusion': 'skipped'}])[0])
        self.assertFalse(A.checks_state([{'name': 'check', 'status': 'in_progress', 'conclusion': None}])[0])
        self.assertFalse(A.checks_state([{'name': 'check', 'status': 'completed', 'conclusion': 'failure'}])[0])


class MergeResultTest(unittest.TestCase):
    """What is checked is exactly the inspected head on main, post files only, with no links (security audit SEC-01)."""

    def setUp(self):
        self.d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.d)
        self.git('init', '-q', '-b', 'main'); self.git('config', 'user.name', 't'); self.git('config', 'user.email', 't@example.org')
        self.put('distribution/queue/a/post.toml', 'a'); self.git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        p = mock.patch.object(A, 'ROOT', self.d); p.start(); self.addCleanup(p.stop)

    def git(self, *a):
        return subprocess.run(['git', *a], cwd=self.d, check=True, capture_output=True, text=True).stdout.strip()

    def put(self, path, text=None, link=None):
        p = os.path.join(self.d, path); os.makedirs(os.path.dirname(p), exist_ok=True)
        os.symlink(link, p) if link else open(p, 'w').write(text)
        self.git('add', '-A'); self.git('commit', '-q', '-m', path)
        return self.git('rev-parse', 'HEAD')

    def merged(self, **kw):
        self.git('checkout', '-q', '-B', 'claude/x', 'origin/main'); head = self.put(**kw)
        self.git('checkout', '-q', '--detach', 'origin/main'); self.git('merge', '-q', '--no-ff', '-m', 'm', head)
        return self.git('rev-parse', 'HEAD'), head

    def test_exact_merge(self):
        ref, head = self.merged(path='distribution/queue/b/post.toml', text='b')
        self.assertEqual(A.merge_problem(ref, head), '')
        self.assertIn('changed', A.merge_problem(ref, '0' * 40))
        self.assertIn('changed', A.merge_problem(head, head))         # not a merge at all

    def test_tools_and_links_refused(self):
        self.assertEqual(A.merge_problem(*self.merged(path='tools/distribute/check.py', text='x')), 'not post-only')
        self.assertIn('link', A.merge_problem(*self.merged(path='distribution/queue/c/post.toml', link='/etc/hostname')))

    def test_checks_run_without_tokens(self):
        with mock.patch.dict(os.environ, {'BOT_GITHUB_TOKEN': 'x', 'OPENAI_API_KEY': 'y', 'PATH': os.environ['PATH']}):
            self.assertFalse({'BOT_GITHUB_TOKEN', 'OPENAI_API_KEY'} & set(A.child_env()))
            self.assertIn('PATH', A.child_env())


if __name__ == '__main__':
    unittest.main()
