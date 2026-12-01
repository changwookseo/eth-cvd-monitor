"""Provisional replay of original saved tangent rules; no date exclusions."""
import json, math
from pathlib import Path
from recovered_feature_bridge import features

def load_rules():
    data=json.loads(Path(__file__).with_name("STAGE3_TANGENT_AUDIT_20261201.json").read_text())
    groups={g["name"]:g["rules"] for g in data["results"]}
    return data["names"], groups["space+lead"]

def evaluate(vector, tolerance=0.0):
    # Strict saved comparator; optional tolerance is diagnostic only.
    names,rules=load_rules()
    hits=[]; unknown=[]
    for k,rule in enumerate(rules):
        terms=[]
        for t in (rule["r"],rule["s"]):
            v=vector.get(names[t["j"]])
            terms.append(None if v is None or not math.isfinite(v) else t["sign"]*(v-t["v"])>tolerance)
        if all(t is True for t in terms): hits.append(k)
        elif False not in terms: unknown.append(k)
    return dict(hits=hits,unknown=unknown,certified=False)

def evaluate_with_recovered_space(tangents, high, low, close, atr, spot, futures, i, direction):
    vector=dict(tangents)
    recovered=features(high,low,close,atr,spot,futures,i,direction)
    for name in ("support","resistance","width","position","spotLead","futureLead"):
        vector[name]=recovered[name]
    return evaluate(vector)
