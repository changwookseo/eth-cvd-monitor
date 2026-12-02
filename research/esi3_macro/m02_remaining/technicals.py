"""Deterministic technical calculations on the existing Coinbase close archive."""
from datetime import date, datetime, timedelta
from math import fsum, isfinite

DAY = timedelta(days=1)
SMA_PERIODS = (20, 50, 100, 200)


def ema(values, length):
    values = list(values)
    if len(values) < length:
        return []
    level = fsum(values[:length]) / length
    result = [level]
    alpha = 2 / (length + 1)
    for value in values[length:]:
        level += alpha * (value - level)
        result.append(level)
    return result


def rsi(closes, length=14):
    gains, losses = [], []
    for previous, current in zip(closes, closes[1:]):
        change = current - previous
        gains.append(max(change, 0))
        losses.append(max(-change, 0))
    gain, loss = fsum(gains[:length]) / length, fsum(losses[:length]) / length
    for up, down in zip(gains[length:], losses[length:], strict=True):
        gain = (gain * (length - 1) + up) / length
        loss = (loss * (length - 1) + down) / length
    if loss == 0:
        return 100.0 if gain else 50.0
    return 100 * gain / (gain + loss)


def indicators(closes):
    if len(closes) < max(SMA_PERIODS):
        raise ValueError("need 200 closes")
    fast, slow = ema(closes, 12), ema(closes, 26)
    macd = [a - b for a, b in zip(fast[14:], slow, strict=True)]
    signal = ema(macd, 9)[-1]
    result = {
        "rsi14": rsi(closes),
        "macd_12_26": macd[-1],
        "macd_signal_9": signal,
        "macd_histogram": macd[-1] - signal,
        **{f"sma{size}": fsum(closes[-size:]) / size for size in SMA_PERIODS},
    }
    assert 0 <= result["rsi14"] <= 100 and all(isfinite(v) for v in result.values())
    return result


def calculate(days, archive):
    dates = sorted(map(date.fromisoformat, archive))
    for start, end in zip(dates, dates[1:]):
        assert end - start == DAY
    assert dates[0].weekday() == 0
    closes = [archive[str(day)]["close"] for day in dates]
    assert all(close > 0 and isfinite(close) for close in closes)
    weekly = [day for day in dates if day.weekday() == 6]
    result = []
    for row in days:
        cutoff = datetime.fromisoformat(row["cutoff"])
        day = date.fromisoformat(row["day"])
        period_output = {}
        for frame, periods in (("1d", dates), ("1w", weekly)):
            eligible = [period for period in periods if period <= day]
            final = str(eligible[-1])
            observed_at = datetime.fromisoformat(archive[final]["observed_at"])
            assert observed_at <= cutoff
            amounts = [archive[str(period)]["close"] for period in eligible]
            cut_periods = [period for period in periods if period <= day]
            assert indicators(amounts) == indicators([closes[(period - dates[0]).days] for period in cut_periods])
            # Independently remove every future daily candle and verify the same weekly endpoint.
            truncated = dates[:(day - dates[0]).days + 1]
            prefix = truncated if frame == "1d" else [d for d in truncated if d.weekday() == 6]
            assert prefix == eligible
            period_output[frame] = {
                "period_end_day_utc": final, "close_boundary": observed_at.isoformat(),
                "published_at": None, "available_by": None, "input_closes": len(amounts),
                "state": "computed_original_publication_unverified", "indicators": indicators(amounts),
            }
        result.append({"day": row["day"], "cutoff": row["cutoff"], **period_output})
    flat = indicators([100.0] * 205)
    assert flat["rsi14"] == 50 and flat["macd_histogram"] == 0 and flat["sma200"] == 100
    assert indicators(list(range(1, 206)))["rsi14"] == 100
    assert indicators(list(range(205, 0, -1)))["rsi14"] == 0
    assert result[0]["1w"]["input_closes"] == 200
    return result
