#!/usr/bin/env bash
# Publish the Workday cache for both boards to the `workday-cache` branch.
# Run from a gabjew90/Job-watcher checkout on a network Workday answers
# (not a GitHub runner); see src/workday_cache.py. Works in temporary
# worktrees, so the checkout it is run from is left untouched.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
tmp=$(mktemp -d)
trap 'git worktree remove --force "$tmp/code" 2>/dev/null; git worktree remove --force "$tmp/pub" 2>/dev/null; rm -rf "$tmp"' EXIT

git fetch -q origin main
git worktree add -q --detach "$tmp/code" FETCH_HEAD
python3 -m pip install -q -r "$tmp/code/requirements.txt"
status=0
(cd "$tmp/code" && python3 -m src.workday_cache --repo gabjew90/Job-watcher \
    --repo gabjew90/Jess-job-board --out "$tmp/out") || status=$?
ls "$tmp"/out/*.json >/dev/null   # nothing fetched: stop before publishing

if git fetch -q origin workday-cache 2>/dev/null; then
  git worktree add -q --detach "$tmp/pub" FETCH_HEAD
else
  git worktree add -q --detach "$tmp/pub" "$(git -C "$tmp/code" rev-parse HEAD)"
  git -C "$tmp/pub" checkout -q --orphan workday-cache-init
  git -C "$tmp/pub" rm -rqf .
fi
mkdir -p "$tmp/pub/workday_cache"
cp "$tmp"/out/*.json "$tmp/pub/workday_cache/"
git -C "$tmp/pub" add -f workday_cache
git -C "$tmp/pub" commit -qm "workday cache $(date -u +%F)"
git -C "$tmp/pub" push -q origin HEAD:refs/heads/workday-cache
git branch -qD workday-cache-init 2>/dev/null || true
exit $status
