"""Recovered spatial candidate features; not certified original tangent definitions."""
import math

def spatial_features(high, low, close, i, atr):
    """Confirmed unique +/-5 pivots, trailing 180 days, prior ATR.
    Width and position are reconstructed candidates, not original certified formulas.
    """
    if i < 15 or not math.isfinite(atr) or atr <= 0:
        return dict(support=None,resistance=None,width=None,position=None)
    lows=[]; highs=[]
    for j in range(max(5,i-180),i-5):
        a=low[j-5:j+6]; b=high[j-5:j+6]
        if low[j]==min(a) and a.count(low[j])==1 and low[j]<close[i]: lows.append(low[j])
        if high[j]==max(b) and b.count(high[j])==1 and high[j]>close[i]: highs.append(high[j])
    s=(close[i]-max(lows))/atr if lows else None
    r=(min(highs)-close[i])/atr if highs else None
    w=s+r if s is not None and r is not None else None
    return dict(support=s,resistance=r,width=w,position=s/w if w else None)

def lead_candidate(imbalance,i,d):
    """Signed onset of imbalance change, reconstructed from core_lead_lag.py.
    Not certified as original spotLead/futureLead; do not apply saved thresholds yet.
    """
    if i<7:return None
    for k in range(1,6):
        j=i-k
        if d*(imbalance[j]-imbalance[j-1])>0 and d*(imbalance[j-1]-imbalance[j-2])<=0:
            if d*(imbalance[i]-imbalance[j-1])>0:return k
    return 0

if __name__=="__main__":
    h=[10.0]*30;l=[8.0]*30;c=[9.0]*30
    h[10]=12;l[12]=6
    assert spatial_features(h,l,c,25,2)==dict(support=1.5,resistance=1.5,width=3.0,position=0.5)
    assert spatial_features(h,l,c,15,2)["support"] is None
    print("Synthetic spatial checks passed; original equivalence not established.")
