"""Diagnostic only: original reaction feature definitions remain unverified."""
import json, math
from pathlib import Path
from recovered_tangent_rule_runner import evaluate as tangent_evaluate

def reaction_evaluate(vector):
    data=json.loads(Path(__file__).with_name("STAGE3_TANGENT_OVERLAP_20261201.json").read_text())
    names=data["names"]
    hits=[]; unknown=[]
    for k,rule in enumerate(data["rules"]):
        terms=[]
        for t in (rule["r"],rule["s"]):
            v=vector.get(names[t["j"]])
            terms.append(None if v is None or not math.isfinite(v) else t["sign"]*(v-t["v"])>0)
        if all(t is True for t in terms): hits.append(k)
        elif False not in terms: unknown.append(k)
    return dict(hits=hits,unknown=unknown,certified=False)

def combined_evaluate(tangent_vector, reaction_vector):
    return dict(tangent=tangent_evaluate(tangent_vector),
                reaction=reaction_evaluate(reaction_vector),
                certified=False, operational=False)
