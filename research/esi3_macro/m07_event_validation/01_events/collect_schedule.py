"""Acquire previously missing documents that certify an earlier schedule announcement."""
from datetime import datetime, timedelta
from pathlib import Path
from collect import HERE, ROOT, fetch
from run import load, write

SOURCES = [("fed_2024_early_calendar.html",
            "https://www.federalreserve.gov/newsevents/pressreleases/monetary20230623a.htm")]
for row in load(ROOT / "m03_quantification/a_economic_events.json"):
    if row["kind"] != "initial_state":
        continue
    day = datetime.fromisoformat(row["available_by"]).date() - timedelta(days=1)
    label = row["indicator"]
    if label == "PCE":
        period = datetime.fromisoformat(row["period"])
        url = f"https://www.bea.gov/news/2026/personal-income-and-outlays-{period:%B}".lower() + "-2026"
    else:
        kind = "cpi" if label == "CPI" else "empsit"
        url = f"https://www.bls.gov/news.release/archives/{kind}_{day:%m%d%Y}.htm"
    SOURCES.append((f"scheduleproof_{label}_{day:%Y%m%d}.html", url))
write(HERE / "schedule_sources.json", [fetch(row) for row in SOURCES])
