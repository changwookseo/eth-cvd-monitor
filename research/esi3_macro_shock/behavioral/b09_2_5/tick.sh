#!/usr/bin/env bash
set -euo pipefail
test "${GITHUB_REPOSITORY:-}" = changwookseo/eth-cvd-monitor
test "${GITHUB_REF:-}" = refs/heads/research/eth-esi-3-macro-shock
test "${GITHUB_EVENT_NAME:-}" = workflow_dispatch
case "${CAPTURE_MODE:-}" in
    canary) ;;
    scheduled) test -z "${CAPTURE_CUTOFF:-}" ;;
    *) exit 2 ;;
esac

ROOT="$(git rev-parse --show-toplevel)"
B="$ROOT/research/esi3_macro_shock/behavioral"
STAGING=refs/heads/research/eth-esi-3-macro-shock-b09-staging
STAGE="$RUNNER_TEMP/b09-stage"
export PYTHONDONTWRITEBYTECODE=1
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'

prior_sha="$(git ls-remote origin "$STAGING" | cut -f1)"
if [[ -n "$prior_sha" ]]; then
    git fetch --no-tags origin "$STAGING"
    test "$(git rev-parse FETCH_HEAD)" = "$prior_sha"
    git worktree add --detach "$STAGE" "$prior_sha"
    previous="$(python -c 'import glob,json,sys; p=sorted(glob.glob(sys.argv[1]+"/observations/*.json")); print(p[-1] if p else "")' "$STAGE")"
    if [[ -n "$previous" ]]; then
        read -r cutoff asof < <(python -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["cutoff"],d["as_of"])' "$previous")
        python "$B/b09_2_3/incremental.py" --store "$STAGE/store" --offline --cutoff "$cutoff" \
            --as-of "$asof" --output "$RUNNER_TEMP/b09-restore.json"
        python - "$previous" "$RUNNER_TEMP/b09-restore.json" <<'PY'
import json,sys
a,b=(json.load(open(name)) for name in sys.argv[1:])
for key in ("cutoff","spot_windows","P3","source_receipts","consecutive_through_cutoff","frozen_results_sha256"):
    assert a[key] == b[key], key
assert b["api_requests"]==0 and b["consecutive_through_cutoff"]==480
print("PASS independent runner restored previous staging observation without an API request")
PY
    fi
else
    git worktree add --detach "$STAGE" HEAD
    git -C "$STAGE" switch --orphan b09-staging-initial
fi
args=()
if [[ -n "${CAPTURE_CUTOFF:-}" ]]; then
    args+=(--cutoff "$CAPTURE_CUTOFF")
fi
mkdir -p "$STAGE/observations"
python "$B/b09_2_3/incremental.py" --store "$STAGE/store" "${args[@]}" --output "$RUNNER_TEMP/b09-observation.json"
stamp="$(python - "$RUNNER_TEMP/b09-observation.json" <<'PY'
import json,os,sys
from datetime import datetime
d=json.load(open(sys.argv[1]))
assert d["consecutive_through_cutoff"]==480 and not d["unresolved_ranges"]
assert d["P3"]["operational_probability"] is None
for receipt in d["new_receipts"]:
    assert receipt["http_status"]==200
d["execution"]={"mode":os.environ["CAPTURE_MODE"],"run_id":int(os.environ["GITHUB_RUN_ID"]),
    "run_attempt":int(os.environ["GITHUB_RUN_ATTEMPT"]),"workflow_sha":os.environ["GITHUB_SHA"]}
with open(sys.argv[1],"w") as result:
    json.dump(d,result,ensure_ascii=False,allow_nan=False,indent=2)
    result.write("\n")
print(datetime.fromisoformat(d["cutoff"]).strftime("%Y%m%dT%H%MZ"))
PY
)"
observation="$STAGE/observations/$stamp.json"
if [[ ! -f "$observation" ]]; then
    cp "$RUNNER_TEMP/b09-observation.json" "$observation"
fi
rm -f "$STAGE/store/.lock"
git -C "$STAGE" add store observations
if ! git -C "$STAGE" diff --cached --quiet; then
    git -C "$STAGE" commit -m "B09 capture $stamp [skip ci]"
    git -C "$STAGE" push origin "HEAD:$STAGING"
fi
saved="$(git -C "$STAGE" rev-parse HEAD)"
test "$(git ls-remote origin "$STAGING" | cut -f1)" = "$saved"
git fetch --no-tags origin "$STAGING"
test "$(git rev-parse FETCH_HEAD)" = "$saved"
git show "$saved:observations/$stamp.json" | cmp - "$observation"
printf 'VERIFIED_STAGING_SHA=%s\n' "$saved"
sha256sum "$observation"
