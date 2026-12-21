#!/usr/bin/env python3
"""Delete branches whose pull request has merged (cleanup, dec 17 2026).

Safe by construction. A branch is deleted only when ALL hold:
  - its most recent pull request (same repository) is merged, and none is open;
  - its tip is exactly the commit the pull request merged from (nothing was pushed after). History was
    rewritten on 2026-12-14, so for pull requests merged before that, whose shas changed, the tip commit
    date must instead not be newer than the merge;
  - the merge is at least --min-age-days old;
  - it is not main, not in PROTECT, and not named in --protect.
Closed-but-unmerged pull requests (held release branches), branches with no pull
request (distribution-log, narration/*, zenodo/*) and open pull requests are never touched.
Default is a dry run. Needs GH_TOKEN (contents: write, pull-requests: read).
Usage: branch_cleanup.py [--delete] [--min-age-days N] [--protect NAME ...]
"""
import argparse, json, os, subprocess, sys
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

REWRITE = datetime(2026, 12, 14, 18, tzinfo=timezone.utc)

PROTECT = {"main", "master", "gh-pages", "distribution-log", "review-calibration",
           "prelaunch-wording", "bsky-feed", "claude/project-thread-gd89wt"}


def gh(path, method="GET"):
    out = subprocess.run(["gh", "api", "-X", method, path], capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError(f"gh api {path}: {out.stderr.strip()[:200]}")
    return json.loads(out.stdout) if out.stdout.strip() else None


def paged(path):
    page, items = 1, []
    while True:
        sep = "&" if "?" in path else "?"
        chunk = gh(f"{path}{sep}per_page=100&page={page}")
        items += chunk
        if len(chunk) < 100:
            return items
        page += 1


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def _unchanged(pr, sha, tip):
    if pr["head"].get("sha") == sha:
        return True
    merged = ts(pr["merged_at"])
    return merged < REWRITE and tip <= merged + timedelta(minutes=1)


def candidates(prs, branches, now, min_age, protect):
    """prs: pull request dicts; branches: {name: (tip sha, tip commit time)}. Returns (delete, kept_reasons)."""
    latest = {}
    for p in prs:
        if p["head"]["repo"] is None:
            continue
        h = p["head"]["ref"]
        if h not in latest or p["number"] > latest[h]["number"]:
            latest[h] = p
    openrefs = {p["head"]["ref"] for p in prs if p["state"] == "open"}
    delete, kept = [], {}
    for b, (sha, tip) in sorted(branches.items()):
        if b in protect:
            kept[b] = "protected"
        elif b in openrefs:
            kept[b] = "open pull request"
        elif b not in latest:
            kept[b] = "no pull request"
        elif not latest[b].get("merged_at"):
            kept[b] = "latest pull request not merged (held or closed)"
        elif not _unchanged(latest[b], sha, tip):
            kept[b] = "commits after the merge"
        elif now - ts(latest[b]["merged_at"]) < timedelta(days=min_age):
            kept[b] = "merged too recently"
        else:
            delete.append(b)
    return delete, kept


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--delete", action="store_true")
    ap.add_argument("--min-age-days", type=float, default=1)
    ap.add_argument("--protect", nargs="*", default=[])
    a = ap.parse_args()
    repo = os.environ.get("GITHUB_REPOSITORY") or sys.exit("GITHUB_REPOSITORY not set")
    prs = [p for p in paged(f"repos/{repo}/pulls?state=all") if p["head"]["repo"] and p["head"]["repo"]["full_name"] == repo]
    names = [b["name"] for b in paged(f"repos/{repo}/branches")]
    merged_heads = {p["head"]["ref"] for p in prs if p.get("merged_at")}
    default = gh(f"repos/{repo}")["default_branch"]
    branches = {}
    for b in names:
        if b in merged_heads:  # only these can qualify; avoids a commit lookup for the rest
            sha = gh(f"repos/{repo}/branches/{quote(b, safe='')}")["commit"]["sha"]
            branches[b] = (sha, ts(gh(f"repos/{repo}/commits/{sha}")["commit"]["committer"]["date"]))
        else:
            branches[b] = ("", datetime.min.replace(tzinfo=timezone.utc))
    protect = PROTECT | set(a.protect) | {default}
    delete, kept = candidates(prs, branches, datetime.now(timezone.utc), a.min_age_days, protect)
    print(f"{repo}: {len(names)} branches, {len(delete)} to delete, {len(kept)} kept")
    failed = 0
    for b in delete:
        try:
            if a.delete:
                gh(f"repos/{repo}/git/refs/heads/{quote(b, safe='/')}", "DELETE")
            print(("deleted " if a.delete else "would delete ") + b)
        except RuntimeError as e:
            failed += 1
            print(f"FAILED {b}: {e}")
    for why in sorted(set(kept.values())):
        print(f"kept ({why}): {sum(1 for v in kept.values() if v == why)}")
    if failed:
        sys.exit(f"{failed} deletion(s) failed")


if __name__ == "__main__":
    main()
