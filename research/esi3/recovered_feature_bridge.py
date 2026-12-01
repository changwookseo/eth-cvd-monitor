"""PART7-8 provisional feature bridge; not the certified final model."""
from recovered_space_lead_candidates import spatial_features, lead_candidate
import math

def features(high, low, close, atr, spot, futures, i, direction):
    if direction not in (-1, 1):
        raise ValueError("direction must be -1 or 1")
    space = spatial_features(high, low, close, i, atr)
    def lead(series):
        if series is None or i < 7 or len(series) <= i:
            return None
        if not all(math.isfinite(v) for v in series[i-7:i+1]):
            return None
        return lead_candidate(series, i, direction)
    return dict(**space, spotLead=lead(spot), futureLead=lead(futures),
                price_flow_alignment=None,
                provenance="PROVISIONAL_NOT_ORIGINAL",
                eligible_for_certified_thresholds=False)
