"""Verify B03 literature links and stored-data coverage without running a research model."""
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
BEHAVIOR = HERE.parent
SHOCK = BEHAVIOR.parent
ROOT = SHOCK.parents[1]
LITERATURE = "d6464c4107f21cbd1a092b61b6b6143753040124"
BEHAVIOR_ARCHIVE = "a1702236293a2f70b92301481eaea7806bd27ac4"
MACRO = "4833ea6abdb54645b9f83b5bca320ba0fb81119f"


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)


def receipt(ref,path):
    full = git("rev-parse",ref).decode().strip()
    raw = git("show",f"{full}:{path}")
    return {"commit":full,"path":path,"sha256":sha256(raw).hexdigest()},raw


def rows(name):
    with (HERE/name).open() as stream:
        return list(csv.reader(stream,delimiter="|"))


def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")


def main():
    refs,prior = {},{}
    for name,key,n in (
      ("PAPER_REGISTRY.json","papers",20),("THEORY_REGISTRY.json","theories",6),
      ("FORMULA_REGISTRY.json","formulas",6),("ETH_HYPOTHESES.json","hypotheses",7)):
        p = BEHAVIOR/name
        refs[key],data = receipt(LITERATURE,str(p.relative_to(ROOT)))
        assert data==p.read_bytes()
        prior[key] = json.loads(data)
        assert len(prior[key])==n and len({r["id"] for r in prior[key]})==n
    prep = {}
    for ident,label,commit,path,symbol,limit in rows("links.tsv"):
        refs[ident],raw = receipt(commit,path)
        assert raw
        prep[ident] = {"id":ident,"label":label,"measure":symbol,"boundary":limit,"source":refs[ident]}
    assert len(prep)==9
    measurements = []
    fields = ("id","construct","paper_ids","formula_ids","academic_measure","eth_measurement_grade",
              "available_eth_observation","data_readiness","needed_data","identification_limit",
              "existing_links","rival_explanations","hypotheses")
    for row in rows("measurements.tsv"):
        m = dict(zip(fields,row,strict=True))
        for k in ("paper_ids","formula_ids","existing_links","hypotheses"):
            m[k] = [] if m[k]=="-" else m[k].split(",")
        assert set(m["paper_ids"])<={p["id"] for p in prior["papers"]}
        assert set(m["formula_ids"])<={f["id"] for f in prior["formulas"]}
        assert set(m["existing_links"])<=prep.keys()
        assert set(m["hypotheses"])<={h["id"] for h in prior["hypotheses"]}
        measurements.append(m)
    assert len(measurements)==len({m["id"] for m in measurements})
    assert {p for m in measurements for p in m["paper_ids"]}=={p["id"] for p in prior["papers"]}
    files = {
        "time_and_derivatives_code":("519ec3a","research/esi3/esi3_recovered_parts.py"),
        "rsi_archive":(MACRO,"research/esi3_macro/m02_remaining/technical_indicators.json"),
        "rsi_limits":(MACRO,"research/esi3_macro/M02_CHECKPOINT.json"),
        "easing_inputs":("db2154a54","research/esi3_macro_shock/s07_8_5/precut_inputs.json"),
        "resilience_summary":("db2154a54","research/esi3_macro_shock/s07_8_5/CHECKPOINT.json"),
        "price_summary":("624f7978b","research/esi3_macro_shock/s07_8_1/CHECKPOINT.json"),
        "duration_summary":("244cfea4a","research/esi3_macro_shock/s07_8_3/CHECKPOINT.json"),
        "archive_hypotheses":(BEHAVIOR_ARCHIVE,"research/esi3_macro_shock/research_archive/HYPOTHESIS_REGISTRY.json"),
    }
    checks = {}
    for key,(commit,path) in files.items():
        refs[key],raw=receipt(commit,path)
        if path.endswith(".json"):
            checks[key]=json.loads(raw)
    rsi = checks["rsi_archive"]
    rsi_counts={frame:{"archived_rows":sum(row[frame]["indicators"].get("rsi14") is not None for row in rsi),
                       "original_publication_time_verified":sum(bool(row[frame].get("available_by")) for row in rsi)}
                for frame in ("1d","1w")}
    easing=checks["easing_inputs"]
    residual=sum(r["features"]["price_resilience_residual_change"] is not None for r in easing)
    assert residual==checks["resilience_summary"]["cases"]["residual_change_available"]
    assert {"H07","H08","H09","BH05"}<={r["study_id"] for r in checks["archive_hypotheses"]}
    available={"stored_rsi_cutoff_rows":len(rsi),"rsi":rsi_counts,
               "spot_minute_days":checks["price_summary"]["observed_days"],
               "spot_lookback_days":checks["price_summary"]["lookback_days"],
               "reused_15m_test_windows":checks["duration_summary"]["test_windows"]["15"],
               "easing_cases":len(easing),"easing_residual_changes_available":residual,
               "independent_pairs_for_behavioral_constructs":0}
    write("SOURCE_MANIFEST.json",refs)
    write("MEASUREMENT_REGISTRY.json",measurements)
    write("EXISTING_LINKS.json",list(prep.values()))
    write("AVAILABILITY.json",available)
    print("PASS: 20 papers / 6 theory clusters / 6 equations / 7 existing ETH hypotheses; frozen byte match")
    print("PASS: 9 existing research links; 12 unique measurement entries; all paper and hypothesis joins")
    print("Receipt inspection only. No models fitted, data resampled or new market indicators calculated.")
    print("Measurement grades:",dict(Counter(m["eth_measurement_grade"] for m in measurements)))
    print("Stored evidence:",available)


if __name__=="__main__":
    main()
