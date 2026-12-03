"""S01 state semantics. No threshold is calibrated or deployed."""
from dataclasses import dataclass
from datetime import datetime, timedelta
from math import isfinite

TAXONOMY = {
    "fed": "event", "us_economic": "event", "boj": "event", "geopolitics": "event",
    "us10y": "continuous", "dxy": "continuous", "usdjpy": "continuous", "oil": "continuous",
    "eth_etf": "etf_flow", "rsi": "technical_descriptive", "macd": "technical_descriptive",
    "sma": "technical_descriptive",
}
SCHEDULED = {"fed", "us_economic", "boj"}


def classify(key, scheduled=None):
    category = TAXONOMY[key]
    if category != "event":
        return category, None
    if scheduled is None and key in SCHEDULED:
        scheduled = True
    return category, {True:"scheduled", False:"unscheduled", None:"unknown_schedule"}[scheduled]


def utc(value):
    if value.utcoffset() is None:
        raise ValueError("clock must be timezone aware")
    return value


def numeric(value):
    return type(value) in (float, int) and isfinite(value)


@dataclass(frozen=True)
class Config:
    # Absolute standardized abnormal reaction thresholds.
    onset_floor: float
    decay_floor: float
    absorption_fraction: float
    minimum_decay_samples: int
    onset_window: timedelta
    max_gap: timedelta
    regime_window: timedelta

    def __post_init__(self):
        if not (numeric(self.onset_floor) and numeric(self.decay_floor)
                and 0 <= self.decay_floor < self.onset_floor and numeric(self.absorption_fraction)
                and 0 < self.absorption_fraction < 1 and type(self.minimum_decay_samples) is int
                and self.minimum_decay_samples >= 2
                and timedelta(0) < self.onset_window <= self.regime_window
                and self.max_gap > timedelta(0)):
            raise ValueError("invalid provisional state configuration")


@dataclass(frozen=True)
class Event:
    event_id: str
    cluster_id: str
    feature: str
    release_at: datetime
    first_seen_at: datetime
    source: str
    release_verified: bool
    scheduled: bool | None = None


@dataclass(frozen=True)
class Observation:
    asof: datetime
    available_at: datetime
    abnormal_reaction: float | None
    evidence_id: str
    fresh: bool = True


def lifecycle(event, observations, config):
    """Return state per causal cutoff. The supplied reaction is observation, never surprise."""
    kind, subtype = classify(event.feature, event.scheduled)
    released, known = utc(event.release_at), utc(event.first_seen_at)
    previous = None
    seen = set()
    onset = None
    same_since = None
    dwell = 0
    state = "no_observed_onset"
    terminal = False
    result = []
    for row in observations:
        cutoff, received = utc(row.asof), utc(row.available_at)
        if previous is not None and cutoff <= previous:
            raise ValueError("cutoffs must increase strictly")
        gap = previous is not None and cutoff - previous > config.max_gap
        previous = cutoff
        x = row.abnormal_reaction
        retention = None
        prior_state = state
        if kind != "event":
            status = "not_event"
        elif cutoff < released or cutoff < known or not event.release_verified or not event.source:
            status = "release_unavailable"
        elif not row.evidence_id or row.evidence_id in seen or received > cutoff or not row.fresh or not numeric(x):
            dwell = 0
            same_since = None
            status = "reaction_unavailable"
        else:
            seen.add(row.evidence_id)
            if gap:
                dwell = 0
                same_since = None
            if terminal:
                status = "decayed" if abs(x) <= config.decay_floor else "post_decay_rebound_review"
            elif onset is None:
                if cutoff - released > config.onset_window:
                    status = "onset_window_closed"
                elif abs(x) >= config.onset_floor:
                    onset, same_since = x, cutoff
                    status = "onset"
                else:
                    status = "no_observed_onset"
            else:
                retention = x / onset
                if retention > 0 and abs(x) >= config.onset_floor:
                    same_since = same_since or cutoff
                else:
                    same_since = None
                if abs(x) <= config.decay_floor:
                    dwell += 1
                    terminal = dwell >= config.minimum_decay_samples
                    status = "decayed" if terminal else "near_baseline_pending"
                else:
                    dwell = 0
                    if retention < 0:
                        status = "reversal"
                    elif retention <= config.absorption_fraction:
                        status = "absorbing"
                    elif same_since is not None and cutoff - same_since >= config.regime_window:
                        status = "persistent_review"
                    else:
                        status = "sustained"
            state = status
        result.append({"asof":cutoff.isoformat(),"event_id":event.event_id,"cluster_id":event.cluster_id,
                       "kind":kind,"subtype":subtype,"state":status,"prior_valid_state":prior_state,
                       "retention":retention,"reaction_evidence_id":row.evidence_id,
                       "prediction_adjustment":None})
    return result


def surprise(actual, expected, unit, expected_unit, expected_at, release_at, cutoff,
             *, actual_verified, expectation_verified):
    """Unit-native candidate difference. Runtime strength calibration belongs to S03."""
    if (not actual_verified or not expectation_verified or not unit or unit != expected_unit
            or not numeric(actual) or not numeric(expected) or expected_at is None
            or release_at is None or not utc(expected_at) < utc(release_at) <= utc(cutoff)):
        return None
    return actual - expected


def abnormal_reaction(pre, post, control_mean, control_sd):
    """Standardized observation, using a prequalified control distribution."""
    if not all(map(numeric, (pre, post, control_mean, control_sd))) or min(pre, post, control_sd) <= 0:
        return None
    return (100 * (post / pre - 1) - control_mean) / control_sd


def policy_context(feature, demonstrably_expected, signed_surprise, qualified_reaction):
    if feature == "boj" and demonstrably_expected and signed_surprise == 0 and not qualified_reaction:
        return "expected_policy_neutral"
    return "direction_unassigned"
