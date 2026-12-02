"""Research-only integration of existing saved PART4-6 definitions.
No operational prediction; historical statistics are not current probabilities.
"""
import json,argparse
from pathlib import Path
from esi3_asof import run
from esi3_limited_reconstruction import breakout_candidate, error_correction, final_decision
from stage3_features import load
from recovered_execution_model import num
from esi3_recovered_parts import flow_alignment, market_shape, market_state, spot_error_condition, touch_reactions, futures_flow_acceleration, touch_close_position, matured_invalidation
ROOT=Path(__file__).parent
def integrate(date, *, historical_signal_audit=True):
    base=run(date, reconstruct=True)
    s,_=load("binance_spot_daily.csv")
    s=[r for r in s if r["open_utc"][:10]<=date]
    f,_=load("binance_futures_daily.csv")
    f=[r for r in f if r["open_utc"][:10]<=date]
    c=[num(r,"close") for r in s];h=[num(r,"high") for r in s];l=[num(r,"low") for r in s]
    tr=[max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1])) if i else h[i]-l[i] for i in range(len(c))]
    d=0;ext=14;start=None
    for i in range(14,len(c)):
        atr=sum(tr[i-14:i])/14
        if not d:
            if c[i]-c[ext]>=1.5*atr:d=1;ext=i;start=i
            elif c[ext]-c[i]>=1.5*atr:d=-1;ext=i;start=i
        elif d==1:
            if c[i]>=c[ext]:ext=i
            elif c[ext]-c[i]>=1.5*atr:d=-1;ext=i;start=i
        else:
            if c[i]<=c[ext]:ext=i
            elif c[i]-c[ext]>=1.5*atr:d=1;ext=i;start=i
    def flow(rows):
        return {str(w):{"buy":sum(num(r,"buy_eth") for r in rows[-w:]),"sell":sum(num(r,"sell_eth") for r in rows[-w:]),"cvd":sum(num(r,"cvd_eth") for r in rows[-w:])} for w in (1,3,7,15)}
    base["part4_observed"]={"direction":d,"confirmation_date":s[start]["open_utc"][:10] if start is not None else None,"extreme_date":s[ext]["open_utc"][:10],"prior_atr14":atr,"spot":flow(s),"futures":flow(f)}
    i = len(c) - 1
    observed_shape = market_shape(c, tr, i, start, d) if start is not None else None
    state = market_state(observed_shape, s, i, d, observed_shape["m7"]) if observed_shape is not None else None
    base["part4_observed"]["market_shape"] = observed_shape
    if state is not None:
        base["part4_observed"]["state_candidate"] = {
            "state": state["state"],
            "age": state["age"],
            "m7_candidate": state["m7"],
            "spot_net7_change_candidate": state["spot_net7_change"],
            "spot15_imbalance": state["spot15_imbalance"],
            "certified": False,
            "provenance": "PART5_1_CURRENT_DATE_JOIN_20261201.json",
        }
    else:
        base["part4_observed"]["state_candidate"] = None
    base["part5"] = {"status": "partial", "rule_diagnostics": base["rule_result"], "selected_signal": None}
    # Preserve retrospective endpoint statistics separately; never use full-period
    # aggregates as an as-of forecast (they include dates after the origin).
    validation=json.loads((ROOT/"PART4_7_FINAL_VALIDATION_20261201.json").read_text())
    checkpoint=json.loads((ROOT/"PART5_3_PROBABILITY_CHECKPOINT_20261201.json").read_text())
    base["part5"]["historical_reference"]={"asof_eligible":False,"reason":"Full-period retrospective aggregates; not date-specific probabilities","part4_validation":validation["aggregate"],"part5_endpoints":checkpoint["part4"],"invalidation":checkpoint["invalidation"],"breakout":checkpoint["breakout"]}
    base["part5"]["current_flow_alignment"] = flow_alignment(s, f, d)
    # PART6 candidate: both confirmed pivot types can act as either level.
    def spatial_features(h,l,c,i,atr):
        levels=[]
        for j in range(max(5,i-180),i-5):
            a=l[j-5:j+6];b=h[j-5:j+6]
            if l[j]==min(a):levels.append(l[j])
            if h[j]==max(b):levels.append(h[j])
        below=[v for v in levels if v<c[i]];above=[v for v in levels if v>c[i]]
        s=(c[i]-max(below))/atr if below else None
        r=(min(above)-c[i])/atr if above else None
        w=s+r if s is not None and r is not None else None
        return dict(support=s,resistance=r,width=w,position=s/w if w else None)
    space=spatial_features(h,l,c,i,atr)
    targets={"support":c[i]-space["support"]*atr if space["support"] is not None else None,"resistance":c[i]+space["resistance"]*atr if space["resistance"] is not None else None}
    refs={}
    for name in ("PART6_4_2_2_CONDITIONAL_TOUCH_20261202.json","PART6_4_2_3_FLOW_STRENGTH_20261202.json"):
        obj=json.loads((ROOT/name).read_text())
        refs[name]={"method":obj["method"],"metrics":{k:{"n":v["n"],"metrics":v["metrics"]} for k,v in obj["result"].items()}}
    base["part6"]={"status":"provisional_targets_connected","targets":targets,"distance_atr":space,"probabilities":None,"historical_reference":refs,"reference_asof_eligible":False,"blocker":"Exact original conditional feature buckets and mature probability replay not connected"}
    # Mature-only diagnostic baseline; not the original conditional model.
    # No distance bucket assumptions or future observations beyond the origin.
    counts={str(w):{str(k):[0,0] for k in (-1,1)} for w in (1,7,30)}
    for j in range(30,i):
        aj=sum(tr[j-14:j])/14
        z=spatial_features(h,l,c,j,aj)
        for k,key in ((-1,"support"),(1,"resistance")):
            if z[key] is None:continue
            level=c[j]+k*z[key]*aj
            for w in (1,7,30):
                if j+w>i:continue
                hit=min(l[j+1:j+w+1])<=level if k==-1 else max(h[j+1:j+w+1])>=level
                a=counts[str(w)][str(k)];a[0]+=1;a[1]+=int(hit)
    base["part6"]["diagnostic_unconditional_touch"]={w:{k:{"n":a[0],"hits":a[1],"p":(a[1]+2)/(a[0]+4)} for k,a in v.items()} for w,v in counts.items()}
    base["part6"]["diagnostic_warning"]="Unconditional nearest-level historical reference only; not original conditional probability or current target forecast."
    def distance_bucket(x):
        return "missing" if x is None else "near" if x<=1 else "mid" if x<=2 else "far"
    base["part6"]["distance_buckets"]={k:distance_bucket(space[k]) for k in ("support","resistance")}
    base["part6"]["distance_bucket_validation"]={"source":"PART4-5 and PART5-1 space derivative join","historical_counts":[413,149,68,61],"recount":[413,149,68,61],"scope":"PART4 forward distance 2025-01-01 to 2026-11-22; PART6 exact equivalence not yet certified"}
    # Candidate replay, not original-equivalent: alignment uses observed ATR trend.
    import math
    from recovered_execution_model import tangent
    logs=[math.log(x) for x in c]
    trends={};td=0;te=14
    for j in range(14,i+1):
        aj=sum(tr[j-14:j])/14
        if td==0:
            if c[j]-c[te]>=1.5*aj:td=1;te=j
            elif c[te]-c[j]>=1.5*aj:td=-1;te=j
        elif td==1:
            if c[j]>=c[te]:te=j
            elif c[te]-c[j]>=1.5*aj:td=-1;te=j
        else:
            if c[j]<=c[te]:te=j
            elif c[j]-c[te]>=1.5*aj:td=1;te=j
        trends[j]=td
    def keys(j,k,z):
        b,a=tangent(logs,j,5)
        v=(distance_bucket(z),k==trends[j],k*b>0,k*a>0,k*(logs[j]-logs[j-7])>0)
        return [v[:n] for n in (2,3,4,5)]
    tables={w:[{} for _ in range(4)] for w in (1,7,30)}
    for j in range(30,i):
        aj=sum(tr[j-14:j])/14
        z=spatial_features(h,l,c,j,aj)
        for k,key in ((-1,"support"),(1,"resistance")):
            if z[key] is None:continue
            level=c[j]+k*z[key]*aj
            for w in tables:
                if j+w>i:continue
                hit=min(l[j+1:j+w+1])<=level+.25*aj if k==-1 else max(h[j+1:j+w+1])>=level-.25*aj
                for tab,kk in zip(tables[w],keys(j,k,z[key])):
                    a=tab.setdefault(kk,[0,0]);a[0]+=1;a[1]+=int(hit)
    candidate={}
    for w in tables:
        candidate[str(w)]={}
        for k,key in ((-1,"support"),(1,"resistance")):
            if space[key] is None:continue
            candidate[str(w)][key]=[]
            for tab,kk in zip(tables[w],keys(i,k,space[key])):
                n,hits=tab.get(kk,(0,0))
                candidate[str(w)][key].append({"n":n,"hits":hits,"p":(hits+2)/(n+4) if n else None})
    base["part6"]["conditional_candidate_ABCD"]=candidate
    base["part6"]["conditional_candidate_warning"]="Research reconstruction only: alignment is target versus observed trend, not certified original flow alignment; no operational selection."
    # Provisional online offset replay, using the candidate A/D keys above.
    def strength(rows,j,k,windows):
        out=[]
        for w in windows:
            prior_rows=rows[max(0,j-w-29):j-w+1]
            if len(prior_rows)<30:return [math.nan]*(2*len(windows))
            prior=sum(num(r,"volume_eth") for r in prior_rows)/len(prior_rows)
            zz=rows[j-w+1:j+1]
            net=sum(num(r,"cvd_eth") for r in zz)
            vol=sum(num(r,"volume_eth") for r in zz)
            out.extend(max(-5,min(5,x)) for x in (10*k*net/vol,10*k*net/w/prior))
        return out
    def vectors(j,k):
        a=strength(s,j,k,(7,15));b=strength(f,j,k,(1,3,7))
        return [a,b,a+b,a+b]
    def sigmoid(x):return 1/(1+math.exp(-max(-40,min(40,x))))
    def predict(p,x,b):return sigmoid(math.log(p/(1-p))+sum(v*t for v,t in zip(x,b)))
    from collections import defaultdict
    extra={}; replay_metrics={}; replay_weights={}; boundary_audit={}
    for w in (1,7,30):
        tabs=[{} for _ in range(4)];pending=defaultdict(list);scores=[[0,0,0.0,0,0.0] for _ in range(8)];weights=[[0.0]*n for n in (4,6,10,10)];steps=[0]*4
        for j in range(30,i+1):
            for kk,xx,pp,y,origin in pending.pop(j,[]):
                for t,key in zip(tabs,kk):
                    a=t.setdefault(key,[0,0]);a[0]+=1;a[1]+=y
                if origin<45 or not all(math.isfinite(v) for x in xx for v in x):continue
                for m,(x,p,b) in enumerate(zip(xx,pp,weights)):
                    pred=predict(p,x,b);lr=.05/math.sqrt(1+steps[m]/200)
                    weights[m]=[v+lr*((y-pred)*t-.02*v) for v,t in zip(b,x)];steps[m]+=1
            aj=sum(tr[j-14:j])/14;z=spatial_features(h,l,c,j,aj)
            for k,key in ((-1,"support"),(1,"resistance")):
                if z[key] is None:continue
                ks=keys(j,k,z[key]);kk=ks
                p=[]
                for t,kv in zip(tabs,kk):
                    n,hit=t.get(kv,(0,0));p.append((hit+2)/(n+4))
                pp=[p[3],p[3],p[3],p[0]]
                xx=vectors(j,k)
                if j==i:
                    extra.setdefault(str(w),{})[key]=[{"model":m,"p":predict(p0,x,b),"updates":n} for m,p0,x,b,n in zip("EFGH",pp,xx,weights,steps)]
                elif j+w<=i:
                    level=c[j]+k*z[key]*aj
                    y=int(min(l[j+1:j+w+1])<=level+.25*aj if k==-1 else max(h[j+1:j+w+1])>=level-.25*aj)
                    pending[j+w].append((kk,xx,pp,y,j))
                    extreme=min(l[j+1:j+w+1]) if k==-1 else max(h[j+1:j+w+1])
                    margin=k*(extreme-level)+.25*aj
                    if abs(margin)<1e-7 and s[j]["open_utc"][:10]>="2022-01-01":
                        boundary_audit.setdefault(str(w),[]).append({"date":s[j]["open_utc"][:10],"direction":k,"level":level,"extreme":extreme,"atr":aj,"margin":margin,"hit":y})
                    if s[j]["open_utc"][:10]>="2022-01-01":
                        preds=p+[predict(p0,x,b) for p0,x,b in zip(pp,xx,weights)]
                        for a,pred in zip(scores,preds):
                            a[0]+=1;a[1]+=int((pred>=.5)==bool(y));a[2]+=(pred-y)**2;a[3]+=y;a[4]+=pred-y
        replay_weights[str(w)]=weights
        replay_metrics[str(w)]={m:{"n":a[0],"accuracy":a[1]/a[0] if a[0] else None,"brier":a[2]/a[0] if a[0] else None,"yes":a[3],"bias":a[4]/a[0] if a[0] else None} for m,a in zip("ABCDEFGH",scores)}
    base["part6"]["conditional_candidate_EFGH"]=extra
    base["part6"]["candidate_replay_metrics"]=replay_metrics
    base["part6"]["boundary_audit"]=boundary_audit
    base["part6"]["flow_model_warning"]="Provisional A/D alignment, strength normalization and online update order require original replay comparison; no operational selection."
    # Compare saved original latest predictions only on their matching origin.
    if date=="2026-11-29":
        original=json.loads((ROOT/"PART6_4_2_2_CONDITIONAL_TOUCH_20261202.json").read_text())["result"]
        audit={}
        full_audit={}
        for w,record in original.items():
            full_audit[w]=[]
            for row in record["latest"]:
                key="support" if row["dir"]==-1 else "resistance"
                for m,(orig,got) in enumerate(zip(row["probs"],candidate[w][key])):
                    full_audit[w].append({"side":key,"model":"ABCD"[m],"original":orig,"candidate":got,"n_delta":got["n"]-orig["n"],"p_delta":got["p"]-orig["p"]})
        base["part6"]["original_ABCD_audit"]=full_audit
        flow_original=json.loads((ROOT/"PART6_4_2_3_FLOW_STRENGTH_20261202.json").read_text())["result"]
        base["part6"]["historical_metric_audit"]={w:{m:{"original":rec["metrics"][idx],"original_yes":rec["yes"],"candidate":replay_metrics[w][m]} for idx,m in enumerate("ABCDEFGH")} for w,rec in flow_original.items()}
        base["part6"]["weight_audit"]={w:[{"model":m,"original":a,"candidate":b,"delta":[y-x for x,y in zip(a,b)]} for m,a,b in zip("EFGH",rec["weights"],replay_weights[w])] for w,rec in flow_original.items()}
        base["part6"]["original_EFGH_audit"]={w:[{"side":key,"model":m,"original":p,"candidate":got["p"],"delta":got["p"]-p} for row in rec["latest"] for key in ["support" if row["dir"]==-1 else "resistance"] for m,p,got in zip("EFGH",row["probs"][4:],extra[w][key])] for w,rec in flow_original.items()}
        for w,record in original.items():
            audit[w]=[]
            for row in record["latest"]:
                key="support" if row["dir"]==-1 else "resistance"
                got=candidate.get(w,{}).get(key,[])
                audit[w].append({"side":key,"original_level":row["level"],"candidate_level":targets[key],"original_A":row["probs"][0],"candidate_A":got[0] if got else None})
        base["part6"]["original_latest_A_audit"]=audit
    raw=json.loads((ROOT/"PART6_1_TARGET_LEVELS_20261201.json").read_text())
    def shape(v):
        if isinstance(v,list):return {"length":len(v),"first":v[:2],"last":v[-1:]}
        if isinstance(v,dict):return {k:({"length":len(x),"first":x[:2],"last":x[-1:]} if isinstance(x,list) else str(x)[:1500]) for k,x in v.items()}
        return str(v)[:1500]
    base["part6"]["original_target_file_schema"]=shape(raw)
    bydate={v["date"]:v for v in raw["rows"]}
    diff=[]; counts={"dates":0,"level_mismatch":0,"atr_mismatch":0}; label_counts={str(w):{"original":0,"candidate":0,"changed":[]} for w in (1,7,30)}
    for j in range(30,i+1):
        dt=s[j]["open_utc"][:10]; orig=bydate.get(dt)
        if orig is None:continue
        counts["dates"]+=1; aj=sum(tr[j-14:j])/14; z=spatial_features(h,l,c,j,aj)
        if abs(aj-orig["atr"])>1e-8:counts["atr_mismatch"]+=1
        for k,key,side in ((-1,"support","down"),(1,"resistance","up")):
            a=orig[side][0]["level"] if orig[side] else None
            b=c[j]+k*z[key]*aj if z[key] is not None else None
            if (a is None)!=(b is None) or (a is not None and b is not None and abs(a-b)>1e-8):
                counts["level_mismatch"]+=1;diff.append({"date":dt,"direction":k,"original":a,"candidate":b,"original_atr":orig["atr"],"candidate_atr":aj,"original_pivots":orig[side][0]["pivots"] if orig[side] else [],"equal_price_pivots":[{"date":s[t]["open_utc"][:10],"high":h[t],"low":l[t],"high_window":h[t-5:t+6],"low_window":l[t-5:t+6]} for t in range(max(5,j-180),j-5) if a is not None and (h[t]==a or l[t]==a)]})
            if a is None or b is None or dt<"2022-01-01":continue
            for w in (1,7,30):
                if j+w>i:continue
                ex=min(l[j+1:j+w+1]) if k==-1 else max(h[j+1:j+w+1])
                x=int(k*(ex-a)+.25*orig["atr"]>=0);y=int(k*(ex-b)+.25*aj>=0)
                q=label_counts[str(w)];q["original"]+=x;q["candidate"]+=y
                if x!=y:q["changed"].append({"date":dt,"direction":k,"original_level":a,"candidate_level":b,"extreme":ex,"original_hit":x,"candidate_hit":y})
    base["part6"]["original_daily_target_audit"]={"counts":counts,"differences":diff,"labels":label_counts}
    # PART7: connect actual causal PART2 EWMA event to existing PART3 diagnostics.
    ew=0.0;prev=0.0;td=0;te=14;last={};events=[]
    for j in range(4,i+1):
        old=td
        if j>=14:
            aj=sum(tr[j-14:j])/14
            if td==0:
                if c[j]-c[te]>=1.5*aj:td=1;te=j
                elif c[te]-c[j]>=1.5*aj:td=-1;te=j
            elif td==1:
                if c[j]>=c[te]:te=j
                elif c[te]-c[j]>=1.5*aj:td=-1;te=j
            else:
                if c[j]<=c[te]:te=j
                elif c[j]-c[te]>=1.5*aj:td=1;te=j
        y=logs[j-4:j+1]
        acc=(2*y[0]-y[1]-2*y[2]-y[3]+2*y[4])/7
        ew=.5*acc+.5*ew
        sign=lambda x:(x>0)-(x<0)
        sd=sign(ew)
        if sd!=sign(prev) and sd==-old and j-last.get(sd,-100)>=4:
            events.append({"date":s[j]["open_utc"][:10],"direction":sd})
            last[sd]=j
        prev=ew
    signal=events[-1] if events and events[-1]["date"]==date else None
    from esi3_asof import existing_vectors
    tangent_archive=json.loads((ROOT/"STAGE3_TANGENT_AUDIT_20261201.json").read_text())
    tangent_names=tangent_archive["names"]
    safe_rules=next(g["rules"] for g in tangent_archive["results"] if g["name"]=="price+flow")
    def price_flow_hits(vector):
        hits = []
        for index, rule in enumerate(safe_rules):
            terms = (rule["r"], rule["s"])
            if all(
                (value := vector.get(tangent_names[term["j"]])) is not None
                and term["sign"] * (value - term["v"]) > 1e-12
                for term in terms
            ):
                hits.append(index)
        return hits

    base["part7_filter_audit"] = {"status": "HISTORICAL_SIGNAL_AUDIT_SKIPPED"}
    if historical_signal_audit:
        # Historical signal-date audit only: saved labels are never live filters.
        original_rows=json.loads((ROOT/"PART5_1_SPOT_RULE_RESTORED_UNION_20261201.json").read_text())["rows"]
        from datetime import date as calendar_date,timedelta
        ranges=[("2020-03-06","2024-12-31"),("2025-01-01","2026-11-29")]
        eligible={e["date"] for e in events if any(a<=e["date"] and calendar_date.fromisoformat(e["date"])+timedelta(days=10)<=calendar_date.fromisoformat(min(b,date)) for a,b in ranges)}
        expected={v["date"] for v in original_rows if any(a<=v["date"] and calendar_date.fromisoformat(v["date"])+timedelta(days=10)<=calendar_date.fromisoformat(min(b,date)) for a,b in ranges)}
        base["part2_signal_audit"]={"expected":len(expected),"actual":len(eligible),"matched":len(expected&eligible),"missing":sorted(expected-eligible),"extra":sorted(eligible-expected),"scope":"historical audit only"}
        # PART7-3: evaluate saved tangent/reaction rules on actual causal signal prefixes.
        from esi3_rule_adapter import run as evaluate_saved_rules
        historical={v["date"]:v for v in original_rows}
        index={v["open_utc"][:10]:j for j,v in enumerate(s)}
        audit_rows=[]
        for event in events:
            dt=event["date"]
            if dt not in eligible:continue
            j=index[dt]
            v,rx=existing_vectors(s[:j+1],f[:j+1],event["direction"])
            result=evaluate_saved_rules(v,rx)
            precision_hits = price_flow_hits(v)
            audit_rows.append({"date":dt,"direction":event["direction"],"historical_status":historical.get(dt,{}).get("status"),"historical_early":historical.get(dt,{}).get("early"),"precision_hits":precision_hits,"tangent_hits":result["tangent"]["hits"],"reaction_hits":result["reaction"]["hits"],"unknown":result["reaction"]["unknown"],"missing_inputs":result["missing_reaction_inputs"]})
        hits=[v for v in audit_rows if v["tangent_hits"] or v["reaction_hits"]]
        base["part7_filter_audit"]={"status":"DIAGNOSTIC_NOT_ADOPTED","n":len(audit_rows),"hits":len(hits),"protected_hits":sum(v["historical_status"] in ("normal","duplicate") for v in hits),"error_hits":sum(v["historical_status"] in ("late","early","other") for v in hits),"rows":audit_rows}
        ph=[v for v in audit_rows if v["precision_hits"]]
        base["part7_filter_audit"]["saved_precision_replay"]={"rules":len(safe_rules),"tolerance":1e-12,"hits":len(ph),"protected":sum(v["historical_status"] in ("normal","duplicate") for v in ph),"errors":sum(v["historical_status"] in ("late","early","other") for v in ph),"expected_hits":78}
    overlap_source = "STAGE3_TANGENT_OVERLAP_20261201.json"
    overlap_archive = json.loads((ROOT / overlap_source).read_text())
    overlap = overlap_archive["result"]
    base["part7_filter_audit"]["historical_reference"] = {
        "source": overlap_source,
        "method": overlap_archive["method"],
        "asof_eligible": False,
        "price_flow_rule_count": len(safe_rules),
        "space_lead_rule_count": len(next(g["rules"] for g in tangent_archive["results"] if g["name"] == "space+lead")),
        "reaction_rule_count": len(overlap_archive["rules"]),
        "counts": {key: overlap[key] for key in ("tangent", "reaction", "overlap", "union", "remaining")},
    }
    spot_match = spot_error_condition(s, i, signal["direction"]) if signal else None
    correction = None
    if signal:
        key = str(signal["direction"])
        correction = error_correction(spot_match, base["part3_pair_diagnostics"][key], base["rule_result"][key])
    selected = signal if correction and correction["status"] == "retained" else None
    current_price_flow = None
    if signal:
        vector, _ = existing_vectors(s, f, signal["direction"])
        current_price_flow = {
            "source": "STAGE3_TANGENT_AUDIT_20261201.json",
            "group": "price+flow",
            "rule_count": len(safe_rules),
            "tolerance": 1e-12,
            "hits": price_flow_hits(vector),
            "used_for_filter": False,
        }
    base["part5"]["selected_signal"] = selected
    base["part5"]["signal_assessment"] = {
        "ewma_candidate": signal,
        "part3_spot_error_condition": spot_match,
        "part3_price_flow_diagnostics": current_price_flow,
        "part3_pair_diagnostics": base["part3_pair_diagnostics"][str(signal["direction"])] if signal else None,
        "error_correction": correction,
        "observed_reversal_today": start == i and i > 14 and trends[i - 1] == -d,
    }
    # Saved PART5-1 reconstruction, independently of the provisional PART4-6 state.
    joined_state = (
        market_state(observed_shape, s, i, d, observed_shape["m7"])
        if observed_shape is not None else None
    )
    if d:
        forward, reverse = ("resistance", "support") if d == 1 else ("support", "resistance")
        spatial_context = {"forward_atr": space[forward], "reverse_atr": space[reverse]}
    else:
        spatial_context = {"forward_atr": None, "reverse_atr": None}
    base["part5"]["state_signal_join"] = {
        "status": "HISTORICAL_RECONSTRUCTION_APPLIED_ASOF",
        "sources": ["PART5_1_CURRENT_DATE_JOIN_20261201.json", "PART5_2_STATE_SIGNAL_JOIN_20261201.json"],
        "state": joined_state,
        "spatial_context": spatial_context,
        "flow_alignment": base["part5"]["current_flow_alignment"],
        "futures_acceleration": futures_flow_acceleration(f, i, d) if d else None,
        "signal_assessment": base["part5"]["signal_assessment"],
        "filter_provenance": "LIMITED_RECONSTRUCTION",
    }
    reactions = touch_reactions(c, h, l, tr, f, trends, i, spatial_features)
    for reaction in reactions:
        reaction["breakout_assessment"] = breakout_candidate(reaction)
        reaction["origin_date"] = s[reaction.pop("origin_index")]["open_utc"][:10]
    base["part5"]["touch_reactions"] = {
        "source": "PART5_2_3_TOUCH_BREAK_LINK_20261201.json",
        "events": reactions,
    }
    # Mature outcomes are observations at this close and have no decision role.
    touch_index = i - 3
    mature_touches = touch_reactions(c, h, l, tr, f, trends, touch_index, spatial_features)
    for event in mature_touches:
        event["origin_date"] = s[event.pop("origin_index")]["open_utc"][:10]
        event["touch_date"] = s[touch_index]["open_utc"][:10]
        position = touch_close_position(c[i], event["direction"], event["level"], 0.25 * event["origin_atr"])
        event["outcome"] = "break" if position == "outside" else position
    invalidation = matured_invalidation(trends, i)
    if invalidation is not None:
        invalidation["origin_date"] = s[invalidation.pop("origin_index")]["open_utc"][:10]
    base["part5"]["observed_endpoints"] = {
        "used_for_forecast": False,
        "touch_day3": {"source": "PART5_2_3_TOUCH_BREAK_LINK_20261201.json", "events": mature_touches},
        "invalidation_day7": {"source": "PART5_2_4_INVALIDATION_20261201.json", "event": invalidation},
    }
    base["part6"]["status"]="USER_APPROVED_CONDITIONAL_RECONSTRUCTION"
    base["part6"]["probabilities"]={"ABCD":candidate,"EFGH":extra}
    base["part6"]["acceptance_run"]=46775113874
    decision = final_decision(
        d, joined_state["state"] if joined_state else None, base["part5"]["current_flow_alignment"],
        signal, correction, reactions, base["part5"]["signal_assessment"]["observed_reversal_today"],
    )
    base["part5"]["decision"] = decision
    base["part5"]["status"] = "LIMITED_RECONSTRUCTION"
    base["part7"] = {
        "status": "PART2_TO_PART6_RECONSTRUCTED_INTEGRATION",
        "part2_signal": signal,
        "last_part2_signal": events[-1] if events else None,
        "part3_selected_diagnostics": base["rule_result"].get(str(signal["direction"])) if signal else None,
        "part4_state": base["part4_observed"],
        "part5_signal_assessment": base["part5"]["signal_assessment"],
        "part5_touch_reactions": base["part5"]["touch_reactions"],
        "part5_flow_alignment": base["part5"]["current_flow_alignment"],
        "part6_targets": targets,
        "part6_probabilities": base["part6"]["probabilities"],
        "final_prediction": decision,
    }
    base["final_prediction"] = decision
    base["status"] = "LIMITED_RECONSTRUCTION_EXECUTED"
    base.pop("blocker", None)
    return base
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--date",required=True)
    p.add_argument("--skip-historical-signal-audit", action="store_true")
    a=p.parse_args()
    result=integrate(a.date, historical_signal_audit=not a.skip_historical_signal_audit)
    out=ROOT/("ESI3_ASOF_PROVISIONAL_"+a.date+".json")
    out.write_text(json.dumps(result,indent=2,allow_nan=False))
    print(json.dumps(result,indent=2,allow_nan=False))
