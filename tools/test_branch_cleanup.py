import unittest
from datetime import datetime, timedelta, timezone
from tools.branch_cleanup import candidates

NOW = datetime(2026, 12, 17, 12, tzinfo=timezone.utc)
def pr(n, ref, state="closed", merged=None):
    return {"number": n, "state": state, "merged_at": merged, "head": {"ref": ref, "repo": {"full_name": "x/y"}}}
OLD = "2026-12-10T00:00:00Z"
T = datetime(2026, 12, 9, tzinfo=timezone.utc)

class T_(unittest.TestCase):
    def run_(self, prs, branches, protect=frozenset({"main"})):
        return candidates(prs, branches, NOW, 1, protect)
    def test_merged_old_deleted(self):
        d, _ = self.run_([pr(1, "a", merged=OLD)], {"a": T}); self.assertEqual(d, ["a"])
    def test_held_closed_unmerged_kept(self):
        d, k = self.run_([pr(1, "a")], {"a": T}); self.assertEqual(d, []); self.assertIn("held", k["a"])
    def test_open_kept(self):
        d, _ = self.run_([pr(1, "a", merged=OLD), pr(2, "a", state="open")], {"a": T}); self.assertEqual(d, [])
    def test_reused_name_latest_unmerged_kept(self):
        d, _ = self.run_([pr(1, "a", merged=OLD), pr(2, "a")], {"a": T}); self.assertEqual(d, [])
    def test_commits_after_merge_kept(self):
        d, _ = self.run_([pr(1, "a", merged=OLD)], {"a": T + timedelta(days=5)}); self.assertEqual(d, [])
    def test_recent_kept(self):
        d, _ = self.run_([pr(1, "a", merged="2026-12-17T06:00:00Z")], {"a": T}); self.assertEqual(d, [])
    def test_no_pr_and_protected_kept(self):
        d, _ = self.run_([pr(1, "p", merged=OLD)], {"nopr": T, "p": T}, frozenset({"p"})); self.assertEqual(d, [])

if __name__ == "__main__":
    unittest.main()
