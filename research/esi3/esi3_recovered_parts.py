"""Documented PART 3–5 calculations used by the causal integration."""
import math

from recovered_execution_model import imbalance, num


def spot_error_condition(spot, i, direction):
    """PART3 spot CVD1/CVD7 conjunction from PRICE_REVERSAL_RESUME_CHECKPOINT."""
    cvd1, cvd7 = (100 * imbalance(spot, i, w) * direction for w in (1, 7))
    if not all(math.isfinite(x) for x in (cvd1, cvd7)):
        return None
    return cvd1 < -2.7131945263499495 and cvd7 > -0.46024268965198434


def prior_atr(true_ranges, i):
    return sum(true_ranges[i - 14:i]) / 14


def market_shape(close, true_ranges, i, start, direction):
    """PART4-2/3 duration, displacement and trailing price derivatives."""
    age = i - start
    atr_at_confirmation = prior_atr(true_ranges, start)
    displacement = direction * (close[i] - close[start])
    returns = [
        math.log(close[j] / close[j - 1]) / (prior_atr(true_ranges, j) / close[j - 1])
        for j in range(max(14, i - 6), i + 1)
    ]
    v = returns[-1]
    a = v - returns[-2] if len(returns) >= 2 else None
    jerk = a - (returns[-2] - returns[-3]) if len(returns) >= 3 else None
    return {
        "age": age,
        "log_move": direction * math.log(close[i] / close[start]),
        "displacement_atr": displacement / atr_at_confirmation,
        "velocity": direction * v,
        "acceleration": direction * a if a is not None else None,
        "jerk": direction * jerk if jerk is not None else None,
        **{
            f"m{w}": direction * sum(returns[-w:]) / w if len(returns) >= w else None
            for w in (3, 5, 7)
        },
    }


def market_state(shape, spot, i, direction, m7):
    """PART4-6 fixed state rules with the caller’s documented m7 convention."""
    if shape is None:
        return None
    change = direction * (
        sum(num(row, "cvd_eth") for row in spot[i - 6:i + 1])
        - sum(num(row, "cvd_eth") for row in spot[i - 13:i - 6])
    )
    spot15 = direction * imbalance(spot, i, 15)
    state = None
    if shape["age"] <= 3:
        state = "initial"
    elif m7 is not None and math.isfinite(change) and math.isfinite(spot15):
        if m7 > 0 and change > 0:
            state = "strengthening"
        elif m7 <= 0 and change <= 0 and spot15 <= 0:
            state = "exhaustion_candidate"
        else:
            state = "slowing"
    return {
        "state": state,
        "age": shape["age"],
        "m7": m7,
        "spot_net7_change": change if math.isfinite(change) else None,
        "spot15_imbalance": spot15 if math.isfinite(spot15) else None,
    }


def flow_alignment(spot, futures, direction):
    """PART5-2-2 alignment relative to the observed ATR trend."""
    alignment = {}
    for name, rows in (("spot", spot), ("futures", futures)):
        net = sum(num(row, "cvd_eth") for row in rows[-7:])
        known = direction in (-1, 1) and len(rows) >= 7 and math.isfinite(net)
        alignment[name] = ("aligned" if direction * net > 0 else "nonaligned") if known else None
    return alignment


def futures_flow_acceleration(futures, i, direction):
    """Direction-adjusted second backward difference of weighted CVD3 / 2."""
    now, prior, before = (imbalance(futures, j, 3) for j in (i, i - 1, i - 2))
    acceleration = direction * (now - 2 * prior + before) / 2
    return acceleration if math.isfinite(acceleration) else None


def touch_close_position(close, direction, level, tolerance):
    offset = direction * (close - level)
    if offset > tolerance:
        return "outside"
    if offset < -tolerance:
        return "inside"
    return "boundary"


def matured_invalidation(trends, i):
    """Describe the completed PART5-2-4 seven-session observation window."""
    origin = i - 7
    direction = trends.get(origin)
    if direction not in (-1, 1):
        return None
    first_flip = next((j - origin for j in range(origin + 1, i + 1) if trends[j] == -direction), None)
    outcome = "oppositeAtEnd" if trends[i] == -direction else "flipThenReturn" if first_flip is not None else "noFlip"
    return {"origin_index": origin, "outcome": outcome, "first_flip_day": first_flip}


def touch_reactions(close, high, low, true_ranges, futures, trends, i, spatial_features):
    """PART5-2-3 first touch through today's close, using the origin ATR band."""
    reactions = {}
    for origin in range(max(14, i - 7), i):
        direction = trends[origin]
        if direction == 0:
            continue
        atr = prior_atr(true_ranges, origin)
        space = spatial_features(high, low, close, origin, atr)
        distance = space["resistance" if direction == 1 else "support"]
        if distance is None:
            continue
        level = close[origin] + direction * distance * atr
        tolerance = 0.25 * atr
        extremes = high if direction == 1 else low
        touched = lambda j: direction * (extremes[j] - level) >= -tolerance
        if not touched(i) or any(touched(j) for j in range(origin + 1, i)):
            continue
        key = (direction, level)
        if key in reactions:
            continue
        reactions[key] = {
            "origin_index": origin,
            "direction": direction,
            "level": level,
            "origin_atr": atr,
            "close_position": touch_close_position(close[i], direction, level, tolerance),
            "futures_acceleration": futures_flow_acceleration(futures, i, direction),
        }
    return list(reactions.values())


def pair_rule_matches(spot, futures, features, direction, rules, space=None):
    """Evaluate published safe PART3 pairs from close-available inputs."""
    vector = {}
    for offset, rows in ((0, spot), (4, futures)):
        for j, window in enumerate((1, 3, 7, 15), offset):
            value = 100 * direction * imbalance(rows, len(rows) - 1, window)
            vector[j] = value if math.isfinite(value) else None
    if vector[0] is not None and vector[4] is not None:
        vector[8] = vector[0] - vector[4]

    def observed(key, lag):
        return features[-1 - lag].get(key) if len(features) > lag else None

    current_oi = observed("oi_eth", 0)
    for index, lag in enumerate((1, 3, 7), 9):
        old_oi = observed("oi_eth", lag)
        if current_oi is not None and old_oi is not None and old_oi > 0:
            vector[index] = 100 * (current_oi / old_oi - 1)
    for index, window in enumerate((1, 3, 7), 12):
        daily = [observed("funding_daily_sum", lag) for lag in range(window)]
        if all(value is not None for value in daily):
            vector[index] = 100 * direction * sum(daily) / window

    if space is not None:
        primary, opposite = ("support", "resistance") if direction == 1 else ("resistance", "support")
        vector.update({16: space[primary], 17: space[opposite]})

    hits, unknown = [], []
    for index, rule in enumerate(rules):
        if not rule["safe"]:
            continue
        terms = []
        for term in (rule["r"], rule["s"]):
            value = vector.get(term["j"])
            terms.append(None if value is None else term["sign"] * (value - term["v"]) > 0)
        if all(term is True for term in terms):
            hits.append(index)
        elif False not in terms:
            unknown.append(index)
    return {
        "hits": hits,
        "unknown": unknown,
        "missing_inputs": sorted({
            rule[side]["j"]
            for rule in rules if rule["safe"]
            for side in ("r", "s") if vector.get(rule[side]["j"]) is None
        }),
    }
