"""Connect stored rule evaluator to explicit feature vectors, without substituting formulas."""
import argparse,json
from pathlib import Path
from recovered_reaction_rule_runner import combined_evaluate
from recovered_tangent_rule_runner import load_rules
ROOT=Path(__file__).parent
def run(tangent_vector,reaction_vector):
    names,rules=load_rules()
    reaction=json.loads((ROOT/"STAGE3_TANGENT_OVERLAP_20261201.json").read_text())
    required=lambda ns,rs:sorted({ns[t["j"]] for r in rs for t in (r["r"],r["s"])})
    missing=lambda keys,v:[k for k in keys if v.get(k) is None]
    mt=missing(required(names,rules),tangent_vector)
    mr=missing(required(reaction["names"],reaction["rules"]),reaction_vector)
    result=combined_evaluate(tangent_vector,reaction_vector)
    return dict(result,missing_tangent_inputs=mt,missing_reaction_inputs=mr,
                rule_count=len(rules)+len(reaction["rules"]),inputs_complete=not(mt or mr))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("vectors");a=p.parse_args()
    v=json.loads(Path(a.vectors).read_text())
    print(json.dumps(run(v["tangent"],v["reaction"]),indent=2))
