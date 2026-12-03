"""Versioned read-only research overlay. Production activation is out of scope."""
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
import argparse
import json
from math import isfinite
from pathlib import Path

VERSION = "s06.research.v1"
REPLAY = "limited_reconstruction"


def dt(value):
    stamp = datetime.fromisoformat(value)
    if stamp.utcoffset() is None:
        raise ValueError("timestamp requires a timezone")
    return stamp


@dataclass(frozen=True)
class Shock:
    event_id: str
    release_at: str
    first_seen_at: str | None
    available_at: str
    asof: str
    expires_at: str
    source_sha256: str
    z5: float
    time_retention: float | None
    recovery_retention: float | None
    absorption_observed: bool = False
    prior_conflict: bool = False
    confirmed_flip: int | None = None
    flip_verified_at: str | None = None
    flip_evidence_sha256: str | None = None
    evidence_tier: str = "verified_observation"


def eligible_shock(shock, cutoff):
    if not shock or not shock.event_id or not shock.source_sha256:
        return False
    try:
        release, available = dt(shock.release_at), dt(shock.available_at)
        if shock.evidence_tier == "historical_completion_proxy":
            observed = shock.first_seen_at is None and release <= available
        else:
            observed = (shock.evidence_tier == "verified_observation" and shock.first_seen_at is not None
                        and release <= dt(shock.first_seen_at) <= available)
        ordered = observed and available <= dt(shock.asof) <= cutoff < dt(shock.expires_at)
    except (TypeError,ValueError):
        return False
    return ordered and type(shock.z5) in (int,float) and isfinite(shock.z5)


def prepare(raw, source_tier, asof, shock, *, original_publication_at=None):
    model = json.loads(raw)
    part = model["part6"]
    final = model["final_prediction"]
    cut = dt(asof)
    if dt(model["available_utc"]) > cut:
        raise ValueError("ETH baseline is future-dated")
    if source_tier not in (REPLAY, "verified_original"):
        raise ValueError("unsupported baseline provenance")
    reconstructed = (model.get("status") == "LIMITED_RECONSTRUCTION_EXECUTED"
                     or final.get("provenance") == "LIMITED_RECONSTRUCTION")
    if source_tier == "verified_original":
        if reconstructed or not original_publication_at or not dt(model["available_utc"])<=dt(original_publication_at)<=cut:
            raise ValueError("eligible original publication evidence required")
    for group in ("ABCD","EFGH"):
        for h in ("1","7","30"):
            for side in ("support","resistance"):
                if len(part["probabilities"][group][h][side]) != 4:
                    raise ValueError("unexpected A-H layout")
    result={"schema":VERSION,"eth3":{"source_tier":source_tier,
       "sha256":sha256(raw).hexdigest(),"asof":model["available_utc"],
       "direction":final,"targets":part["targets"],"probabilities":part["probabilities"]},
       "cutoff":asof,"variants":{},"probability_adjustment":None,"target_adjustment":None}
    result["variants"]["A"]={"status":"unchanged_baseline","projected_reaction":None,"alert":None}
    if not eligible_shock(shock,cut) or (source_tier=="verified_original" and shock.evidence_tier!="verified_observation"):
        for key in "BCDEFG":
            result["variants"][key]={"status":"unavailable_return_baseline","projected_reaction":None,"alert":None}
        return result
    result["event"]={"id":shock.event_id,"release_at":shock.release_at,"first_seen_at":shock.first_seen_at,
                     "available_at":shock.available_at,"asof":shock.asof,"expires_at":shock.expires_at,
                     "sha256":shock.source_sha256,"evidence_tier":shock.evidence_tier}
    z=shock.z5
    u,v=(x if type(x) in (float,int) and isfinite(x) else None
         for x in (shock.time_retention,shock.recovery_retention))
    flip=None
    if shock.evidence_tier=="verified_observation" and shock.flip_verified_at and shock.flip_evidence_sha256:
        try:
            if dt(shock.release_at)<=dt(shock.flip_verified_at)<=cut:
                flip=shock.confirmed_flip
        except (TypeError,ValueError):
            pass
    direction=final.get("candidate_direction")
    if direction not in (-1,1):
        direction=final.get("observed_direction")
    projections={"B":z,"C":z*u if u is not None else None,"D":z*v if v is not None else None,
                 "E":z*(1+v)/2 if v is not None else None,
                 "F":z*(1+u+v)/3 if u is not None and v is not None else None}
    for name,score in projections.items():
        if score is None or not isfinite(score):
            status="unavailable_return_baseline"
        elif direction not in (-1,1) or not score:
            status="direction_unresolved"
        elif flip==-direction and score*direction<0:
            status="verified_trend_invalidation_context"
        elif shock.prior_conflict and shock.absorption_observed:
            status="resume_baseline_context"
        elif score*direction<0:
            status="delay_review"
        else:
            status="continuation_context"
        result["variants"][name]={"status":status,"projected_reaction":score,"alert":None}
    result["variants"]["G"]={"status":"unchanged_baseline","projected_reaction":None,
      "alert":"opposing_observed_reaction" if direction in (-1,1) and z*direction<0 else None}
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline",type=Path)
    parser.add_argument("--cutoff",required=True)
    parser.add_argument("--source-tier",choices=(REPLAY,"verified_original"),default=REPLAY)
    parser.add_argument("--original-publication-at",help="Timestamp from independently qualified original evidence")
    parser.add_argument("--research-shock",type=Path)
    args=parser.parse_args()
    shock=Shock(**json.loads(args.research_shock.read_bytes())) if args.research_shock else None
    print(json.dumps(prepare(args.baseline.read_bytes(),args.source_tier,args.cutoff,shock,original_publication_at=args.original_publication_at),
                     ensure_ascii=False,indent=2,allow_nan=False))


if __name__=="__main__":
    main()
