"""M01 isolated input gate; no baseline mutation or probability adjustment."""
from datetime import datetime
from copy import deepcopy
import json
from pathlib import Path
CONTRACT=json.loads(Path(__file__).with_name("M01_INPUT_CONTRACT.json").read_text())
def timestamp(s):
    d=datetime.fromisoformat(s.replace("Z","+00:00"))
    if d.tzinfo is None: raise ValueError("timezone required")
    return d
def combine(baseline, records, asof):
    cutoff=timestamp(asof)
    accepted={}
    rejected={}
    for key, record in records.items():
        if key not in CONTRACT["allowed"]:
            rejected[key]="not allowlisted"; continue
        if not isinstance(record,dict) or set(record)!=set(CONTRACT["required_record_fields"]):
            rejected[key]="invalid record schema"; continue
        try:
            if record["status"]!="VERIFIED" or record["unit"]!=CONTRACT["allowed"][key] or record["value"] is None or not record["source"]:
                raise ValueError("unverified or invalid record")
            o,p,f=map(timestamp,(record["observed_at"],record["published_at"],record["fetched_at"]))
            if not o<=p<=f<=cutoff: raise ValueError("timestamp order or future data")
        except (ValueError,TypeError,AttributeError) as e:
            rejected[key]=str(e); continue
        accepted[key]=deepcopy(record)
    return {"baseline":deepcopy(baseline),"external_context":accepted,"rejected":rejected,"missing":sorted(set(CONTRACT["allowed"])-set(accepted)),"interpretation_policy":CONTRACT["policy"],"probability_adjustment":None}
