#!/usr/bin/env bash
# land_on_main.sh: put a machine-made commit straight onto main once its checks pass (founder "All three", Dec 18 2026).
#
#   tools/land_on_main.sh <branch-name> <title> <body> -- <check command> [&& more checks]
#
# Used by the narration catch-up (media.yml). Not by the Zenodo DOI write-back: that changes signed packages, and the
# signing key is not available to Actions. Actions may not open pull requests in this repository, so the catch-up
# used to push a branch and open an "escalation" issue for an agent to
# merge by hand: 17 such issues in the week to Dec 18, and repeat catch-ups stacked up while one waited. Now:
#   1. the caller has made ONE commit on top of the main it checked out;
#   2. this script replays it onto the newest main, runs the privacy check, the site build check and the caller's
#      own check, and pushes to main (up to 5 tries when main moves);
#   3. pushes by the workflow token start no other workflow, so it dispatches the site deploy (pages.yml) itself;
#   4. if a check fails or the push keeps losing, it falls back to the old path: push <branch-name> and open the
#      escalation issue, so nothing is lost and a person or agent still sees it.
# Needs GH_TOKEN with contents: write, actions: write and issues: write.
set -uo pipefail
branch="$1"; title="$2"; body="$3"; shift 3
[ "${1:-}" = "--" ] && shift
check="$*"
repo="${GITHUB_REPOSITORY:?}"

escalate() {
  git push --quiet --force origin "HEAD:refs/heads/$branch" || true
  gh api "repos/$repo/issues" -f title="Merge $title from branch $branch" \
    -f body="Landing on main failed ($1). Open a pull request from \`$branch\` and merge it once checks pass. $body" \
    -f "labels[]=escalation" --jq .html_url
  exit 0
}

# Checkouts are shallow, so replay the one commit with cherry-pick (needs only its parent) rather than rebase.
commit=$(git rev-parse HEAD)
for i in 1 2 3 4 5; do
  git fetch --quiet origin main || { sleep $((i * 5)); continue; }
  git reset --quiet --hard origin/main
  # Main already has exactly these files (another run landed the same change): nothing to do.
  if git diff --quiet HEAD "$commit" -- $(git diff --name-only "$commit~1" "$commit"); then
    echo "Already on main: nothing to land ($title)"; exit 0
  fi
  if ! git cherry-pick --allow-empty "$commit" >/dev/null; then
    git cherry-pick --abort; git reset --quiet --hard "$commit"; escalate "the commit no longer applies to main"
  fi
  fail() { git reset --quiet --hard "$commit"; escalate "$1"; }
  python3 tools/privacy_check.py >/dev/null || fail "privacy check"
  python3 build.py --check >/dev/null || fail "build.py --check"
  if [ -n "$check" ]; then bash -c "$check" || fail "check: $check"; fi
  if git push --quiet origin HEAD:main; then
    echo "Landed on main: $(git rev-parse --short HEAD) ($title)"
    gh api -X POST "repos/$repo/actions/workflows/pages.yml/dispatches" -f ref=main >/dev/null \
      || echo "::warning::could not start the site deploy; the daily rebuild (09:23 UTC) publishes it"
    exit 0
  fi
  sleep $((i * 5))
done
git reset --quiet --hard "$commit"
escalate "main kept moving during 5 push attempts"
