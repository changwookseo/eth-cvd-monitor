"""Frozen B06 one-row-per-cluster inference for admitted comparisons."""
from random import Random
from statistics import mean

from admission import FAMILY

DRAWS = 10_000


def paired_interval(differences):
    rng = Random(606)
    draws = sorted(mean(rng.choices(differences, k=len(differences))) for _ in range(DRAWS))
    return draws[249], draws[9749]


def paired_inference(pairs):
    """Pairs contain cluster, reference binary score, candidate binary score."""
    if len(pairs) < 30 or len({row[0] for row in pairs}) != len(pairs):
        raise ValueError("requires at least 30 distinct, admitted event clusters")
    if any(type(x) is not bool or type(y) is not bool for _, x, y in pairs):
        raise ValueError("scores must carry explicit binary semantics")
    changes = [int(y)-int(x) for _,x,y in pairs]
    total = abs(sum(changes))
    rng = Random(607)
    extreme = sum(abs(sum(c if rng.getrandbits(1) else -c for c in changes)) >= total for _ in range(DRAWS))
    return {"n":len(pairs), "difference":mean(changes), "ci95":paired_interval(changes),
            "p_raw":(extreme+1)/(DRAWS+1), "up":changes.count(1),"down":changes.count(-1)}


def holm(raw):
    if set(raw) - set(FAMILY) or any(not 0 <= p <= 1 for p in raw.values()):
        raise ValueError("invalid p values for the fixed A–G family")
    values = sorted((raw.get(key,1),key) for key in FAMILY)
    maximum = 0
    adjusted = {}
    for index,(p,key) in enumerate(values):
        maximum = max(maximum,min(1,p*(len(values)-index)))
        adjusted[key] = {"raw": p, "adjusted": maximum, "tested":key in raw}
    return adjusted
