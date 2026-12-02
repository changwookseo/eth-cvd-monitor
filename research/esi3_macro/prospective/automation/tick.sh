#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 GIT_TERMINAL_PROMPT=0
branch=research/eth-esi-3-macro
ref=refs/heads/$branch
area=research/esi3_macro/prospective
cd -- "$(dirname -- "$0")/../../../.."
test "$(git branch --show-current)" = "$branch"
test "$(git remote get-url origin | sed 's/\.git$//')" = https://github.com/changwookseo/eth-cvd-monitor
lock=$(git rev-parse --git-path m07-automation.lock)
exec 9>"$lock"
flock -n 9 || { echo 'Another M07 tick owns this checkout'; exit 0; }

git fetch --no-tags --filter=blob:none origin "$ref"
remote=$(git rev-parse FETCH_HEAD)
if test -n "$(git status --porcelain --untracked-files=all)"; then
    echo 'Collector checkout has pending changes. Inspect before resuming.' >&2
    exit 1
fi
if ! git merge-base --is-ancestor HEAD "$remote"; then
    echo 'Local commits are pending or diverged. Inspect before resuming.' >&2
    exit 1
fi
git merge --ff-only "$remote"
run=$(date -u +%Y%m%dT%H%M%S.%NZ)
log=$(mktemp)
trap 'cat "$log"; rm -f "$log"' EXIT
printf 'started_utc=%s\nbase_commit=%s\n' "$run" "$remote" >"$log"
inbox=${M07_INBOX:-"$area/verified_inbox"}
if test -d "$inbox"; then
    python3 "$area/automation/intake.py" "$area/ledger" "$inbox" >>"$log" 2>&1
else
    printf 'verified_evidence_inbox=unconfigured\n' >>"$log"
fi
python3 "$area/official_feeds.py" >>"$log" 2>&1
python3 "$area/collect.py" collect --daily-research --repo "$PWD" >>"$log" 2>&1
python3 "$area/collect.py" audit >>"$log" 2>&1
python3 "$area/m08_gate.py" >>"$log" 2>&1
git add -- "$area/ledger" "$area/daily_supply/M08_ENTRY_STATUS.json"
if git diff --cached --quiet; then
    echo 'No new ledger records; no push needed.' >>"$log"
    exit 0
fi
mkdir -p "$area/automation/runs"
cp "$log" "$area/automation/runs/$run.log"
git add -- "$area/automation/runs/$run.log"
git commit -m "Capture M07 prospective evidence $run"
commit=$(git rev-parse HEAD)
git push origin "HEAD:$ref"
git fetch --no-tags --filter=blob:none origin "$ref"
verified=$(git rev-parse FETCH_HEAD)
git merge-base --is-ancestor "$commit" "$verified"
git diff --exit-code "$commit" "$verified" -- "$area/ledger" "$area/daily_supply/M08_ENTRY_STATUS.json" "$area/automation/runs/$run.log"
echo "verified_remote_commit=$verified"
