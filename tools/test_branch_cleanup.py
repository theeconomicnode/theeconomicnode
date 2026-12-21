import unittest
from datetime import datetime, timedelta, timezone
from tools.branch_cleanup import candidates

NOW = datetime(2026, 12, 17, 12, tzinfo=timezone.utc)
def pr(n, ref, state="closed", merged=None, sha="s1"):
    return {"number": n, "state": state, "merged_at": merged, "head": {"ref": ref, "sha": sha, "repo": {"full_name": "x/y"}}}
OLD = "2026-12-10T00:00:00Z"
T = ("s1", datetime(2026, 12, 9, tzinfo=timezone.utc))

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
        d, _ = self.run_([pr(1, "a", merged=OLD)], {"a": ("s2", T[1] + timedelta(days=5))}); self.assertEqual(d, [])
    def test_new_sha_with_old_date_kept(self):
        late = "2026-12-16T00:00:00Z"  # after the Dec 14 rewrite: sha must match exactly
        d, _ = self.run_([pr(1, "a", merged=late)], {"a": ("s2", datetime(2026, 12, 9, tzinfo=timezone.utc))}); self.assertEqual(d, [])
    def test_rewritten_history_uses_date(self):
        d, _ = self.run_([pr(1, "a", merged=OLD)], {"a": ("rewritten", datetime(2026, 12, 9, tzinfo=timezone.utc))}); self.assertEqual(d, ["a"])
    def test_recent_kept(self):
        d, _ = self.run_([pr(1, "a", merged="2026-12-17T06:00:00Z")], {"a": T}); self.assertEqual(d, [])
    def test_no_pr_and_protected_kept(self):
        d, _ = self.run_([pr(1, "p", merged=OLD)], {"nopr": T, "p": T}, frozenset({"p"})); self.assertEqual(d, [])

if __name__ == "__main__":
    unittest.main()
