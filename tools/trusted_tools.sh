#!/usr/bin/env bash
# trusted_tools.sh: before a job that holds our keys works on a waiting branch, make the working copy run only main's code
# (security audit SEC-01, December 30, 2026). The branch stays text to read: its posts, pages and translations.
# Run main's own copy, from the branch's checkout, with origin/main fetched:
#   git show origin/main:tools/trusted_tools.sh | bash
# Exit 1 (skip the branch) when it holds a file link, which could point at a file outside the repository.
# Changes the working copy only: commit named folders afterwards, never everything.
set -eu
if [ -n "$(git ls-tree -r HEAD | grep '^120000' || true)" ]; then
  echo "::error::this branch holds a file link, which could point outside the repository: skipped"; exit 1
fi
# A folder or file in the top folder that main lacks could stand in for one of Python's own modules when build.py runs.
git ls-tree --name-only origin/main | LC_ALL=C sort > "${RUNNER_TEMP:-/tmp}/top-main"
git ls-tree --name-only HEAD | LC_ALL=C sort | LC_ALL=C comm -23 - "${RUNNER_TEMP:-/tmp}/top-main" | while IFS= read -r f; do rm -rf -- "./$f"; done
# The tools, the top folder's Python files, and what the post reviewer is told to check come from main.
git restore --source=origin/main --worktree -- tools ':(glob)*.py' distribution/VOICE.md distribution/WRITING-STANDARD.md \
  distribution/reviews-before-stamps.txt
