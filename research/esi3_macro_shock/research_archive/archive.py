"""Versioned read-only source catalog. No research code is imported or executed."""
import argparse
from collections import defaultdict
import csv
from fnmatch import fnmatchcase
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MACRO = "research/esi3_macro"
SHOCK = "research/esi3_macro_shock"
PREFIX = SHOCK + "/research_archive/"
R5_ANCHOR = "8950de63eb21a8c542289b92d24807f86b75d021"
DELTA_BUNDLE = "macro-operational-delta.bundle"
SNAPSHOTS = {
    "MACRO": {"commit":"4833ea6abdb54645b9f83b5bca320ba0fb81119f","scope":MACRO},
    "SHOCK": {"commit":"db2154a5402987a1dd4d1792de7d03c8a25c4bcd","scope":SHOCK},
}
REGISTRIES = ("HYPOTHESIS_REGISTRY.json","FORMULA_REGISTRY.json","RESULT_REGISTRY.json")
REF = re.compile(r"^[a-f0-9]{40}$")
STATUS = {"design_only","available","partial","unavailable","not_executed"}
DISPATCH = {
    "이더 3.0 통합":"INTEGRATED_REPORT_CALL_RULES.md",
    "매크로 연구 정본":"MASTER_RESEARCH_INDEX.md",
    "매크로 가설 전체":"HYPOTHESIS_REGISTRY.json",
    "매크로 함수 전체":"FORMULA_REGISTRY.json",
    "매크로 연구 결과":"RESULT_REGISTRY.json",
    "매크로 보류 연구":"RESEARCH_RESUME.md",
    "매크로 결합 후보":"INTEGRATION_MAP.md",
    "매크로 연구 이어서":"RESEARCH_RESUME.md",
    "행동 연구 데이터베이스":"../behavioral/b08/README.md",
    "행동 수급 관찰":"../behavioral/b09_2/REPORT.md",
    "행동 수급 최신 검증":"../behavioral/b09_2_1/REPORT.md",
    "행동 수급 공급 검증":"../behavioral/b09_2_2/REPORT.md",
    "행동 수급 증분 준비":"../behavioral/b09_2_3/REPORT.md",
    "행동 수급 운영 승인":"../behavioral/b09_2_4/OPERATIONS.md",
    "행동 수급 운영 시험":"../behavioral/b09_2_5/REPORT.md",
}
ROLES = ("method","code","data","samples","results","uncertainty","checks","errors","checkpoint","logs")


def need(condition,message):
    if not condition:
        raise ValueError(message)


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)


def read(path):
    return json.loads(path.read_bytes())


def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n")


def content(commit,path):
    return git("show",f"{commit}:{path}")


def listed(commit,scope):
    result = {}
    for record in git("ls-tree","-r","-z",commit,"--",scope).split(b"\0"):
        if not record:
            continue
        meta,path = record.decode().split("\t",1)
        mode,kind,sha = meta.split()
        if kind=="blob" and not path.startswith(PREFIX):
            result[path] = {"blob":sha,"mode":mode}
    return result


def history(commit,scope):
    return git("log","--full-history","--format=%H%x09%aI%x09%s","--name-status","--no-renames",
               commit,"--",scope)


def compress(raw):
    return gzip.compress(raw,mtime=0)


def relevant(paths,scope,patterns):
    found = set()
    for pattern in patterns:
        matches = {path for path in paths if (
          fnmatchcase(path[len(scope)+1:],pattern) or
          any(fnmatchcase(part,pattern) for part in parents(path[len(scope)+1:])))}
        need(matches,f"scope not found: {scope}/{pattern}")
        found.update(matches)
    return sorted(found)


def parents(path):
    pieces = path.split("/")
    return ["/".join(pieces[:n]) for n in range(1,len(pieces))]


def rank(path):
    # Keep focused receipts readable. The complete inventory preserves every file.
    parts = path.split("/")
    return (any(d in ("raw","objects","receipts","runs","slots") for d in parts[:-1]),len(parts),path)


def roles(path):
    name = path.rsplit("/",1)[-1].lower()
    result = set()
    if name.endswith((".py",".js",".sh",".yml",".yaml")):
        result.add("code")
    if name.endswith(".md") or any(s in name for s in ("method","contract","protocol","parameter","calibration","admission")):
        result.add("method")
    if any(s in name for s in ("manifest","sources","source_","lineage")):
        result.add("data")
    if any(s in name for s in ("sample","rows","paths","pairs","registry","evidence_panel","observation","cases","predictions","matched")):
        result.add("samples")
    if any(s in name for s in ("result","summary","decision","report","score","correlations","coverage","validation")):
        result.add("results")
    if any(s in name for s in ("score","correlations","result","calibration","paired","intensity","report")):
        result.add("uncertainty")
    if any(s in name for s in ("audit","test","verify","verification","validation","admission","sha256")):
        result.add("checks")
    if any(s in name for s in ("error","failure","audit","unqualified","remaining","blocker")):
        result.add("errors")
    if any(s in name for s in ("checkpoint","canonical","entry_status","resume")):
        result.add("checkpoint")
    if name.endswith(".log"):
        result.add("logs")
    return result


def make_receipt(commit,path,blob):
    return {"commit":commit,"path":path,"blob":blob,
            "sha256":sha256(content(commit,path)).hexdigest()}


def seed():
    need(not any((HERE/name).exists() for name in REGISTRIES),"seed exists; append a revision instead")
    trees = {key:listed(v["commit"],v["scope"]) for key,v in SNAPSHOTS.items()}
    inventory = {key:meta|{"files":trees[key]} for key,meta in SNAPSHOTS.items()}
    (HERE/"TREE_INVENTORY.json.gz").write_bytes(compress(json.dumps(inventory,sort_keys=True).encode()))
    for key,meta in SNAPSHOTS.items():
        (HERE/f"{key}_HISTORY.txt.gz").write_bytes(compress(history(meta["commit"],meta["scope"])))
    datasets = [[],[],[]]
    receipts = {}
    notes = {sid:(availability,variables,links.split(",")) for sid,availability,variables,links in
             csv.reader((HERE/"formula_notes.tsv").open(),delimiter="|")}
    for fields in csv.reader((HERE/"catalog.tsv").open(),delimiter="|"):
        sid,parents_text,status,goal,summary,decision,limit,resume,patterns_text = fields
        stream = "MACRO" if sid[0] in "MR" else "SHOCK"
        commit,scope = (SNAPSHOTS[stream][k] for k in ("commit","scope"))
        patterns = patterns_text.split(",")
        files = relevant(trees[stream],scope,patterns)
        by_role = {role:[p for p in sorted(files,key=rank) if role in roles(p) and not rank(p)[0]][:5]
                   for role in ROLES}
        extra = [scope+"/"+p for p in notes.get(sid,(None,None,[]))[2]]
        need(set(extra)<=trees[stream].keys(),f"formula source missing: {sid}")
        for path in sorted(set(p for group in by_role.values() for p in group)|set(extra)):
            blob = trees[stream][path]["blob"]
            key = commit+":"+path
            if key not in receipts:
                receipts[key] = make_receipt(commit,path,blob)
        by_role = {k:[commit+":"+p for p in ps] for k,ps in by_role.items()}
        common = {"study_id":sid,"revision":1}
        original_refs = by_role["method"]+by_role["checkpoint"]
        h = common | {"parents":[] if parents_text=="-" else parents_text.split(","),
                      "purpose":goal,"hypothesis":goal,"hypothesis_kind":"source_research_summary",
                      "status":status,"source_refs":original_refs,"resume":resume}
        unavailable = sid in ("M09","S09","M08")
        default_availability = "not_executed" if unavailable else ("available" if by_role["code"] else "design_only")
        availability,variables,_ = notes.get(sid,(default_availability,
            "Exact inputs and settings are preserved in the linked method/code and the full source inventory.",[]))
        formula = common | {"availability":availability,
            "original_definition_refs":by_role["method"],"implementation_refs":by_role["code"],
            "variables_and_parameters":variables,"formula_source_refs":[commit+":"+p for p in extra],
            "missing_original":limit if unavailable or "미확보" in limit else None}
        result = common | {"status":status,"summary":summary,"decision":decision,"exclusion_or_limit":limit,
           "resume":resume,"snapshot":stream,"source_commit":commit,"scope_patterns":patterns,
           "source_file_count":len(files),"evidence":by_role,
           "uncertainty_policy":"Links may contain intervals or explicitly report absence; no interval is inferred.",
           "missing_evidence_roles":[role for role,refs in by_role.items() if not refs]}
        for target,row in zip(datasets,(h,formula,result),strict=True):
            target.append(row)
    for sid,links,goal,limit,resume in csv.reader((HERE/"queue.tsv").open(),delimiter="|"):
        common = {"study_id":sid,"revision":1}
        parents_ids = links.split(",")
        datasets[0].append(common|{"parents":parents_ids,"purpose":goal,"hypothesis":goal,
            "hypothesis_kind":"user_requested_unexecuted","status":"미실행 가설","source_refs":[],"resume":resume})
        datasets[1].append(common|{"availability":"not_executed","original_definition_refs":[],"implementation_refs":[],
            "missing_original":"Executable formula has not been specified for this new hypothesis."})
        datasets[2].append(common|{"status":"미실행 가설","summary":limit,"decision":"채택 없음","exclusion_or_limit":limit,
            "resume":resume,"snapshot":None,"source_commit":None,"scope_patterns":[],"source_file_count":0,
            "evidence":{role:[] for role in ROLES},"missing_evidence_roles":list(ROLES)})
    for name,rows in zip(REGISTRIES,datasets,strict=True):
        write(name,rows)
    write("SOURCE_RECEIPTS.json",receipts)


def verified_receipt(receipt,trees,deep=True):
    commit,path = receipt["commit"],receipt["path"]
    need(REF.fullmatch(commit) and path.startswith("research/") and ".." not in Path(path).parts,
         f"invalid source locator {commit}:{path}")
    key = (commit,str(Path(path).parent))
    if key not in trees:
        trees[key] = listed(commit,key[1])
    need(trees[key].get(path,{}).get("blob")==receipt["blob"],f"blob mismatch: {path}")
    if deep:
        need(sha256(content(commit,path)).hexdigest()==receipt["sha256"],f"SHA256 mismatch: {path}")


def keys(rows):
    return [(r["study_id"],r["revision"]) for r in rows]


def validate(base=None,source_ref="HEAD",deep=True):
    registries = [read(HERE/name) for name in REGISTRIES]
    receipts = read(HERE/"SOURCE_RECEIPTS.json")
    identity = keys(registries[0])
    need(all(keys(rows)==identity for rows in registries),"registries disagree on identities/order")
    need(len(identity)==len(set(identity)),"duplicate identity")
    required = ({f"M{i:02}" for i in range(10)} | {f"R{i}" for i in range(1,6)}
                | {f"S{i:02}" for i in range(10)} | {f"M07-{i}" for i in range(1,9)}
                | {f"S07-{a}" for a in "ABCDEFG"} | {"S07-8"} | {f"S07-8-{i}" for i in range(1,6)}
                | {f"H{i:02}" for i in range(1,10)})
    need(required<={sid for sid,_ in identity},"required research stage or hypothesis missing")
    seen = defaultdict(int)
    known = {sid for sid,_ in identity}
    sources = set()
    for h,f,r in zip(*registries,strict=True):
        sid,revision = h["study_id"],h["revision"]
        need(revision==seen[sid]+1,f"nonconsecutive revision: {sid}")
        seen[sid] = revision
        need(set(h["parents"])<=known-{sid},f"invalid parent: {sid}")
        need(all(h.get(k) for k in ("purpose","hypothesis","status","resume")),f"incomplete hypothesis {sid}")
        need(f["availability"] in STATUS,f"invalid formula state {sid}")
        need(all(r.get(k) for k in ("status","summary","decision","exclusion_or_limit","resume")),f"incomplete result {sid}")
        need(set(r["evidence"])==set(ROLES),f"missing evidence roles: {sid}")
        need(set(r["missing_evidence_roles"])=={k for k,v in r["evidence"].items() if not v},f"missingness mismatch: {sid}")
        sources.update(h["source_refs"]+f["original_definition_refs"]+f["implementation_refs"]+f.get("formula_source_refs",[]))
        sources.update(ref for refs in r["evidence"].values() for ref in refs)
    need(sources<=receipts.keys(),"unresolved source receipt references")
    inventory = json.loads(gzip.decompress((HERE/"TREE_INVENTORY.json.gz").read_bytes()))
    bundle_heads = git("bundle","list-heads",str(HERE/DELTA_BUNDLE)).decode().splitlines()
    need([line.split()[0] for line in bundle_heads]==[inventory["MACRO"]["commit"]],"recovery bundle tip differs")
    git("merge-base","--is-ancestor",R5_ANCHOR,source_ref)
    covered = set()
    for stream,snapshot in inventory.items():
        commit,scope = snapshot["commit"],snapshot["scope"]
        need(listed(commit,scope)==snapshot["files"],f"incomplete frozen inventory {stream}")
        need(gzip.decompress((HERE/f"{stream}_HISTORY.txt.gz").read_bytes())==history(commit,scope),
             f"history differs: {stream}")
        covered.update((path,meta["blob"]) for path,meta in snapshot["files"].items())
    assigned = defaultdict(set)
    for r in registries[2]:
        stream = r.get("snapshot")
        if stream:
            snapshot = inventory[stream]
            need(r["source_commit"]==snapshot["commit"],"snapshot commit mismatch")
            actual = relevant(snapshot["files"],snapshot["scope"],r["scope_patterns"])
            need(len(actual)==r["source_file_count"],f"scope count mismatch: {r['study_id']}")
            assigned[stream].update(actual)
        elif r["source_commit"]:
            need(len(r["scope_patterns"])==1,"registered scope must be exact")
            exact = listed(r["source_commit"],r["scope_patterns"][0])
            need(len(exact)==r["source_file_count"],"registered scope count mismatch")
            for path in exact:
                need(r["source_commit"]+":"+path in receipts,f"registered source receipt missing: {path}")
    for stream,snapshot in inventory.items():
        need(assigned[stream]==set(snapshot["files"]),f"snapshot paths not assigned to a study: {stream}")
    need(set(inventory["SHOCK"]["files"])<=set(listed(source_ref,SHOCK)),"previous SHOCK source deleted")
    trees = {}
    for key,receipt in receipts.items():
        need(key==receipt["commit"]+":"+receipt["path"],"invalid receipt key")
        verified_receipt(receipt,trees,deep)
        covered.add((receipt["path"],receipt["blob"]))
    for scope in (SHOCK,MACRO):
        extra = [(path,meta["blob"]) for path,meta in listed(source_ref,scope).items()
                 if (path,meta["blob"]) not in covered]
        need(not extra,f"unregistered source paths or revisions in {scope}: {[p for p,_ in extra][:12]}")
    if base:
        for name,rows in zip(REGISTRIES,registries,strict=True):
            old = json.loads(content(base,PREFIX+name))
            need(rows[:len(old)]==old,f"prior entries were overwritten: {name}")
        deleted = git("diff","--name-only","--diff-filter=D",base,source_ref,"--",SHOCK,MACRO).decode().splitlines()
        need(not deleted,f"previous source deleted: {deleted[:12]}")
        old_log = content(base,PREFIX+"DECISION_HISTORY.md")
        need((HERE/"DECISION_HISTORY.md").read_bytes().startswith(old_log),"decision history overwritten")
        old_receipts = json.loads(content(base,PREFIX+"SOURCE_RECEIPTS.json"))
        need(all(receipts.get(k)==v for k,v in old_receipts.items()),"prior receipts were overwritten")
        for name in ("TREE_INVENTORY.json.gz","MACRO_HISTORY.txt.gz","SHOCK_HISTORY.txt.gz",DELTA_BUNDLE):
            need((HERE/name).read_bytes()==content(base,PREFIX+name),f"prior inventory/history overwritten: {name}")
    print(f"PASS {len(identity)} revisions / {len(known)} IDs; {len(receipts)} source receipts; "
          f"{sum(len(x['files']) for x in inventory.values())} pinned paths; SHA256 deep={deep}")


def register(descriptor):
    """Append metadata for a committed stage without touching source artifacts."""
    bundle = read(descriptor)
    commit,scope = bundle["commit"],bundle["scope"]
    need(isinstance(commit,str) and REF.fullmatch(commit),"pin a full commit SHA")
    need(scope.startswith((SHOCK+"/",MACRO+"/")) and not scope.startswith(PREFIX),"invalid study scope")
    tree = listed(commit,scope)
    need(tree,"empty committed scope")
    registries = [read(HERE/name) for name in REGISTRIES]
    receipts = read(HERE/"SOURCE_RECEIPTS.json")
    sid = bundle["study_id"]
    revision = 1+sum(row["study_id"]==sid for row in registries[0])
    supplied = bundle["evidence"]
    need(set(supplied)==set(ROLES),"explicitly provide every evidence role using [] where absent")
    for role,paths in supplied.items():
        need(set(paths)<=tree.keys(),f"unknown committed paths for {role}")
    # Every blob in this stage is checked and indexed, including files outside summary roles.
    for path,meta in tree.items():
        key = commit+":"+path
        receipts[key] = make_receipt(commit,path,meta["blob"])
    evidence = {role:[commit+":"+path for path in paths] for role,paths in supplied.items()}
    common = {"study_id":sid,"revision":revision}
    h,f,r = (bundle[k] | common for k in ("hypothesis","formula","result"))
    known = {row["study_id"] for row in registries[0]}
    need(set(h["parents"])<=known-{sid},"bundle contains unknown or self-referencing parents")
    need(all(h.get(k) for k in ("purpose","hypothesis","status","resume")),"incomplete bundle hypothesis")
    need(f["availability"] in STATUS,"invalid bundle formula availability")
    need(all(r.get(k) for k in ("status","summary","decision","exclusion_or_limit","resume")),
         "incomplete bundle result")
    need(evidence["checkpoint"] and (evidence["results"] or f["availability"]=="not_executed"),
         "a result registration needs a checkpoint and a result (unless not executed)")
    h["source_refs"] = evidence["method"]+evidence["checkpoint"]
    f.update(original_definition_refs=evidence["method"],implementation_refs=evidence["code"])
    r.update(snapshot=None,source_commit=commit,scope_patterns=[scope],source_file_count=len(tree),evidence=evidence,
             missing_evidence_roles=[role for role,refs in evidence.items() if not refs])
    for name,rows,row in zip(REGISTRIES,registries,(h,f,r),strict=True):
        write(name,rows+[row])
    write("SOURCE_RECEIPTS.json",receipts)
    with (HERE/"DECISION_HISTORY.md").open("a") as stream:
        stream.write(f"\n- {sid} r{revision} · `{commit}` · {r['decision']} ({r['exclusion_or_limit']})\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command",required=True)
    sub.add_parser("seed")
    check = sub.add_parser("check")
    check.add_argument("--base",help="last verified archive commit for append-only comparison")
    check.add_argument("--source-ref",default="HEAD")
    check.add_argument("--metadata-only",action="store_true")
    add = sub.add_parser("register")
    add.add_argument("descriptor",type=Path)
    call = sub.add_parser("call")
    call.add_argument("phrase",choices=DISPATCH)
    args = parser.parse_args()
    if args.command=="seed":
        seed()
    elif args.command=="check":
        validate(args.base,args.source_ref,not args.metadata_only)
    elif args.command=="register":
        register(args.descriptor)
    else:
        print((HERE/DISPATCH[args.phrase]).read_text(),end="")
        if args.phrase in ("매크로 연구 정본","매크로 보류 연구","매크로 결합 후보","매크로 연구 이어서"):
            latest = {r["study_id"]:r for r in read(HERE/"RESULT_REGISTRY.json")}
            print("\n## 현재 목록과 재개 위치\n")
            for sid,row in latest.items():
                if args.phrase=="매크로 연구 정본" or any(x in row["status"]+" "+row["decision"]
                                                         for x in ("보류","미실행","미착수","제한","연구","독립")):
                    print(f"- {sid} r{row['revision']} · {row['status']} · {row['decision']} · {row['resume']}")


if __name__=="__main__":
    main()
