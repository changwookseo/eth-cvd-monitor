"""Verify three consecutive real SHOCK dispatches using read-only remote evidence."""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import gzip
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
REPO="changwookseo/eth-cvd-monitor"
SHOCK="research/eth-esi-3-macro-shock"
STAGING="refs/heads/"+SHOCK+"-b09-staging"
ACTIVATED="738dca9331ac63095866afe634a45d69dfaab882"

def call(*args):
    return subprocess.check_output(args,cwd=ROOT)

def stamp(value):
    return datetime.fromisoformat(value).astimezone(timezone.utc)

def main():
    head=call("git","ls-remote","origin",STAGING).decode().split()[0]
    call("git","fetch","--quiet","--no-tags","origin",STAGING)
    assert call("git","rev-parse","FETCH_HEAD").decode().strip()==head
    known={int(line) for line in (47241241803,47241738896,47243361044,47243574756,47262142992)}
    runs=json.loads(call("gh","api",f"repos/{REPO}/actions/workflows/395981496/runs?branch=research%2Feth-esi-3-macro-shock&per_page=25"))["workflow_runs"]
    paths=call("git","ls-tree","-r","--name-only",head,"observations").decode().splitlines()
    objects=defaultdict(list)
    for path in paths:
        raw=call("git","show",f"{head}:{path}")
        observation=json.loads(raw)
        execution=observation.get("execution",{})
        if execution.get("mode")=="scheduled":
            objects[execution["run_id"]].append((path,observation,sha256(raw).hexdigest()))

    execution_files=(".github/workflows/schedule-test.yml",
                     str((HERE/"tick.sh").relative_to(ROOT)))
    original=tuple(call("git","show",f"{ACTIVATED}:{path}") for path in execution_files)
    verified=[]
    for run in sorted(runs,key=lambda row:row["created_at"]):
        if run["id"] in known or run["conclusion"]!="success" or run["event"]!="workflow_dispatch" or run["head_branch"]!=SHOCK:
            continue
        if len(objects[run["id"]])!=1:
            continue
        assert tuple(call("git","show",f"{run['head_sha']}:{path}") for path in execution_files)==original
        path,observation,digest=objects[run["id"]][0]
        execution=observation["execution"]
        assert execution["workflow_sha"]==run["head_sha"] and execution["run_attempt"]==run["run_attempt"]
        assert observation["consecutive_through_cutoff"]==480 and not observation["unresolved_ranges"]
        assert observation["api_requests"]>=1 and observation["new_receipts"]
        created=stamp(run["created_at"])
        cutoff=stamp(observation["cutoff"])
        assert created.minute%5==3 and timedelta()<=created-cutoff<timedelta(minutes=5)
        saved=[]
        for receipt in observation["new_receipts"]:
            a,b=(int(stamp(receipt[field]).timestamp())//60 for field in ("window_start","requested_cutoff"))
            digest_raw=receipt["sha256"]
            name=f"store/objects/{digest_raw[:2]}/{digest_raw}.json.gz"
            gz=call("git","show",f"{head}:{name}")
            raw=gzip.decompress(gz)
            assert sha256(gz).hexdigest()==receipt["gzip_sha256"] and sha256(raw).hexdigest()==digest_raw
            rows=json.loads(raw)
            assert [int(row[0]) for row in rows]==[m*60000 for m in range(a,b)]
            assert all(int(row[6])==int(row[0])+59999 for row in rows)
            saved.append({"range_start":receipt["window_start"],"range_end":receipt["requested_cutoff"],"minute_count":len(rows),"sha256":digest_raw})
        timing=json.loads(call("gh","api",f"repos/{REPO}/actions/runs/{run['id']}/timing"))
        assert timing["billable"]["UBUNTU"]["total_ms"]==0
        verified.append({"run_id":run["id"],"created_at":run["created_at"],"url":run["html_url"],
            "duration_ms":timing["run_duration_ms"],"billed_ubuntu_ms":0,"cutoff":observation["cutoff"],
            "observation_path":path,"observation_sha256":digest,"new_ranges":saved})
    consecutive=[]
    for item in verified:
        if consecutive and stamp(item["cutoff"])-stamp(consecutive[-1]["cutoff"])!=timedelta(minutes=5):
            consecutive=[]
        consecutive.append(item)
        if len(consecutive)==3:
            break
    print(json.dumps({"observed_at":datetime.now(timezone.utc).isoformat(),"staging_sha":head,"verified":verified,"consecutive":consecutive},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
