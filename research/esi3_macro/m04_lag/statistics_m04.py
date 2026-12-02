"""Dependence-aware descriptive estimates and multiplicity controls."""
import numpy as np
from scipy.stats import rankdata

MIN_N = 10
REPS = 499


def correlations(x, y):
    """Pearson and rank-Pearson, pairwise complete, last axis is time."""
    valid = np.isfinite(x) & np.isfinite(y)
    x, y = np.where(valid, x, np.nan), np.where(valid, y, np.nan)

    def pearson(a, b):
        n = valid.sum(axis=-1, keepdims=True)
        am = np.divide(np.nansum(a, axis=-1, keepdims=True), n, out=np.zeros_like(n, float), where=n > 0)
        bm = np.divide(np.nansum(b, axis=-1, keepdims=True), n, out=np.zeros_like(n, float), where=n > 0)
        da, db = a - am, b - bm
        d = np.sqrt(np.nansum(da * da, axis=-1) * np.nansum(db * db, axis=-1))
        return np.divide(np.nansum(da * db, axis=-1), d, out=np.full_like(d, np.nan), where=d > 0)

    return (pearson(x, y), pearson(rankdata(x, axis=-1, nan_policy="omit"),
                                  rankdata(y, axis=-1, nan_policy="omit")))


def nonoverlap(records, start="support_start", end="support_end"):
    kept = []
    for row in sorted(records, key=lambda r: (r[end], r[start], r["day"])):
        if not kept or row[start] >= kept[-1][end]:
            kept.append(row)
    return kept


def block_indices(n, size, seed=20261202):
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, n - size + 1, size=(REPS, int(np.ceil(n / size))))
    return (starts[..., None] + np.arange(size)).reshape(REPS, -1)[:, :n]


def correlation_result(rows, calendar, size):
    n = len(rows)
    discrete = nonoverlap(rows)
    result = {"n": n, "n_joint_nonoverlap": len(discrete), "block_days": size,
              "pearson": None, "spearman": None, "status": "insufficient_pairs"}
    if n < MIN_N:
        return result
    x, y = [np.array([r[k] for r in rows], float) for k in ("x", "eth_return_percent")]
    rs = correlations(x, y)
    if not np.isfinite(rs).all():
        return result | {"status": "constant_variable"}
    result["status"] = "computed"
    result["pearson"], result["spearman"] = [{"r": float(r), "ci95": None, "p_block_approx": None}
                                             for r in rs]
    if len(discrete) >= MIN_N:
        sx, sy = [[r[k] for r in discrete] for k in ("x", "eth_return_percent")]
        result["nonoverlap_sensitivity"] = [
            float(v) if np.isfinite(v) else None for v in correlations(np.array(sx), np.array(sy))
        ]
    lookup = {row["day"]: row for row in rows}
    indices = [i for i, date in enumerate(calendar) if date in lookup]
    span = indices[-1] - indices[0] + 1
    if span < 4 * size or len({i // size for i in indices}) < 4:
        return result | {"inference": "too_few_calendar_blocks"}
    days = calendar[indices[0]:indices[-1] + 1]
    bx, by = [np.array([lookup.get(d, {}).get(k, np.nan) for d in days]) for k in ("x", "eth_return_percent")]
    draw = block_indices(len(days), size)
    bx, by = bx[draw], by[draw]
    enough = (np.isfinite(bx) & np.isfinite(by)).sum(axis=1) >= MIN_N
    for name, draws in zip(("pearson", "spearman"), correlations(bx[enough], by[enough]), strict=True):
        draws = draws[np.isfinite(draws)]
        if len(draws) < REPS * 0.8:
            continue
        stat = result[name]
        r = stat["r"]
        stat.update(ci95=np.quantile(draws, [0.025, 0.975]).tolist(),
                    p_block_approx=float((1 + np.count_nonzero(np.abs(draws - r) >= abs(r))) / (len(draws) + 1)),
                    bootstrap_draws=len(draws))
    return result


def holm(results):
    stats = [row[name] for row in results for name in ("pearson", "spearman")
             if row.get(name) and row[name]["p_block_approx"] is not None]
    stats.sort(key=lambda x: x["p_block_approx"])
    running = 0.0
    for i, stat in enumerate(stats):
        running = max(running, min(1.0, (len(stats) - i) * stat["p_block_approx"]))
        stat["p_holm"] = running
    return len(stats)


def regime_difference(up, down, calendar, size):
    """Estimate the up-minus-down correlation difference with shared calendar draws."""
    result = {"n": len(up) + len(down), "n_up": len(up), "n_down": len(down), "block_days": size,
              "pearson": None, "spearman": None, "status": "insufficient_group_pairs"}
    if min(len(up), len(down)) < MIN_N:
        return result
    estimates = []
    for group in (up, down):
        x, y = [np.array([row[k] for row in group]) for k in ("x", "eth_return_percent")]
        estimates.append(correlations(x, y))
    differences = np.subtract(*estimates)
    if not np.isfinite(differences).all():
        return result | {"status": "constant_variable"}
    result["status"] = "computed_difference"
    result["pearson"], result["spearman"] = [
        {"r": float(d), "ci95": None, "p_block_approx": None} for d in differences]
    indexed = [{r["day"]: r for r in group} for group in (up, down)]
    occupied = [[i for i, day in enumerate(calendar) if day in lookup] for lookup in indexed]
    first, last = min(x[0] for x in occupied), max(x[-1] for x in occupied)
    if last - first + 1 < 4 * size or min(len({i // size for i in group}) for group in occupied) < 4:
        return result | {"inference": "too_few_calendar_blocks"}
    days = calendar[first:last + 1]
    draw = block_indices(len(days), size)
    values, sufficient = [], []
    for lookup in indexed:
        x, y = [np.array([lookup.get(day, {}).get(k, np.nan) for day in days])[draw]
                for k in ("x", "eth_return_percent")]
        sufficient.append(np.isfinite(x).sum(axis=1) >= MIN_N)
        values.append(correlations(x, y))
    for i, name in enumerate(("pearson", "spearman")):
        delta = (values[0][i] - values[1][i])[sufficient[0] & sufficient[1]]
        delta = delta[np.isfinite(delta)]
        if len(delta) >= REPS * .8:
            observed = result[name]["r"]
            result[name].update(ci95=np.quantile(delta, [.025, .975]).tolist(),
                                p_block_approx=float((1 + np.count_nonzero(np.abs(delta - observed) >= abs(observed))) /
                                                     (len(delta) + 1)), bootstrap_draws=len(delta))
    return result
