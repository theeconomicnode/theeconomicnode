import os, sys, unittest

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


if __name__ == '__main__':
    unittest.main()
