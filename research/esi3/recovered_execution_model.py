"""Runnable provisional ESI3 replay. Not original-equivalent; never use historical dates as filters."""
import csv,json,math
from pathlib import Path
from recovered_feature_bridge import features
from recovered_reaction_rule_runner import reaction_evaluate
from recovered_tangent_rule_runner import evaluate
ROOT=Path(__file__).parent
def read(name):
    with (ROOT/'data'/name).open() as f:
        return {next(iter(r.values()))[:10]:r for r in csv.DictReader(f)}
def num(r,k):
    try:return float(r[k])
    except (KeyError,ValueError,TypeError):return math.nan
def imbalance(rows,i,w):
    if i<w-1:return math.nan
    z=rows[i-w+1:i+1];v=sum(num(r,'volume_eth') for r in z)
    return sum(num(r,'cvd_eth') for r in z)/v if v>0 else math.nan
def tangent(a,i,w):
    if i<w-1:return (math.nan,math.nan)
    y=a[i-w+1:i+1];m=(w-1)/2;x=[k-m for k in range(w)]
    q=sum(t*t for t in x)/w
    b=sum(t*v for t,v in zip(x,y))/sum(t*t for t in x)
    c=sum((t*t-q)*v for t,v in zip(x,y))/sum((t*t-q)**2 for t in x)
    return b+2*c*m,2*c
def main():
    s=read('binance_spot_daily.csv');f=read('binance_futures_daily.csv');oi=read('binance_oi_daily.csv')
    dates=sorted(s);sr=[s[d] for d in dates];fr=[f.get(d,{}) for d in dates]
    h=[num(r,'high') for r in sr];l=[num(r,'low') for r in sr];c=[num(r,'close') for r in sr]
    tr=[max(h[i]-l[i],abs(h[i]-c[i-1]),abs(l[i]-c[i-1])) if i else h[i]-l[i] for i in range(len(c))]
    sp=[imbalance(sr,i,3) for i in range(len(c))];fu=[imbalance(fr,i,3) for i in range(len(c))]
    series={'p':[100*math.log(v) for v in c],'s':[100*v for v in sp],'f':[100*v for v in fu]}
    rows=[];ew=prev=0;direction=0;ext=14;last={}
    for i in range(14,len(c)):
        atr=sum(tr[i-14:i])/14;old=direction
        if not direction:
            if c[i]-c[ext]>=1.5*atr:direction=1;ext=i
            elif c[ext]-c[i]>=1.5*atr:direction=-1;ext=i
        elif direction==1:
            if c[i]>=c[ext]:ext=i
            elif c[ext]-c[i]>=1.5*atr:direction=-1;ext=i
        else:
            if c[i]<=c[ext]:ext=i
            elif c[i]-c[ext]>=1.5*atr:direction=1;ext=i
        y=[math.log(v) for v in c[i-4:i+1]]
        ew=.5*(2*y[0]-y[1]-2*y[2]-y[3]+2*y[4])/7+.5*ew
        d=(ew>0)-(ew<0);pd=(prev>0)-(prev<0);prev=ew
        if not d or d==pd or d!=-old or i-last.get(d,-100)<4:continue
        last[d]=i
        v={}
        for k,a in series.items():
            for w in (3,5,7):
                slope,acc=tangent(a,i,w);prior,_=tangent(a,i-1,w)
                for name,val in [('slope',slope),('acc',acc),('delta',slope-prior)]:v[f'{k}{w}_{name}']=d*val
        space=features(h,l,c,atr,sp,fu,i,d)
        v.update({k:space[k] for k in ('support','resistance','width','position','spotLead','futureLead')})
        reaction={k:space[k] for k in ('support','resistance','width','position')}
        # Missing original reaction/alignment definitions intentionally not invented.
        a=num(oi.get(dates[i],{}),'oi_eth');b=num(oi.get(dates[i-3],{}),'oi_eth')
        reaction['oi3']=100*(a/b-1) if b>0 else None
        t=evaluate(v);r=reaction_evaluate(reaction)
        rows.append(dict(date=dates[i],direction=d,tangent=t,reaction=r,operational=False))
    out=dict(status='PROVISIONAL_PARTIAL_REPLAY',signals=len(rows),tangent_hits=sum(bool(r['tangent']['hits']) for r in rows),reaction_hits=sum(bool(r['reaction']['hits']) for r in rows),unknown_reaction=sum(bool(r['reaction']['unknown']) for r in rows),rows=rows)
    (ROOT/'RECOVERED_EXECUTION_RESULT.json').write_text(json.dumps(out,indent=2,allow_nan=False))
    print({k:v for k,v in out.items() if k!='rows'})
if __name__=='__main__':main()
