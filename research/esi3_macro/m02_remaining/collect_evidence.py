"""Fetch new timing/provenance evidence only. The original M02 archives are read-only."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
NY = "https://www.newyorkfed.org/medialibrary/media/markets/survey/2026/"
GH = "https://api.github.com/repos/changwookseo/eth-cvd-monitor"
URLS = {
    "fed_usmpd.xlsx": "https://www.frbsf.org/wp-content/uploads/USMPD.xlsx",
    "boj_itc_preview.pdf": "https://itc-m.objects.xtenit.com/itc/ITC_-_BoJ_Meeting_Preview.pdf",
    "boj_jun_poll.html": "https://finance.yahoo.com/economy/policy/articles/boj-set-raise-key-rate-040735569.html",
    "boj_sep_poll.html": "https://www.investing.com/news/economy-news/boj-to-raise-rates-to-125-this-month-reach-175-faster-than-expected-reuters-poll-4894676",
    "boj_jul_preview.html": "https://www.newsquawk.com/headlines/preview-boj-policy-announcement-due-31st-july-2026-during-the-tokyo-lunch-break",
    "etf_sep02_syndication.html": "https://www.kucoin.com/fil/news/insight/ETH/6a990d5c5acca50007b9607b",
    "etf_sep10_syndication.html": "https://www.kucoin.com/news/insight/ETH/6aa3fb8dccf4ec00077cd83f",
    "etf_sep18_syndication.html": "https://www.kucoin.com/news/insight/ETH/6aae170d62cf370007431757",
    "etf_sep21_syndication.html": "https://www.kucoin.com/news/insight/ETH/6ab22ab874fd460007c4b4fd",
    "boj_jul_report.html": "https://www.investing.com/news/economy-news/boj-keeps-rates-steady-signals-further-rate-hikes-4826717",
    "boj_oct_predecision.html": "https://www.investing.com/news/economy-news/bank-of-japan-may-raise-inflation-forecast-stand-pat-on-rates-sources-say-4958806",
    "nara_public_inspection.html": "https://www.archives.gov/federal-register/public-inspection/about.html",
    "boj_oct_report.html": "https://www.investing.com/news/economy-news/analysts-react-to-boj-decision-to-keep-rates-steady-4985754",
    "dxy_ice_methodology.pdf": "https://www.ice.com/publicdocs/data/ICE_FX_Indexes_Methodology.pdf",
    "dxy_nyse_methodology.pdf": "https://www.nyse.com/publicdocs/nyse/indices/ICE_FX_Indexes_Methodology.pdf",
    "dxy_ice_2021_notice.pdf": "https://www.ice.com/publicdocs/equity_indices/notices/DXY_ICE_FX_Indices_Methodology_Updates_20210311.pdf",
    "etf_wayback_sep02.html": "https://web.archive.org/web/20260902150418id_/https://farside.co.uk/ethereum-etf-flow-all-data/",
    "etf_wayback_nearest.json": "https://archive.org/wayback/available?url=farside.co.uk/ethereum-etf-flow-all-data/&timestamp=20260901",
    "coinbase_candle_docs.html": "https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles",
    "etf_wayback_index.json": "https://web.archive.org/cdx/search/cdx?url=farside.co.uk/ethereum-etf-flow-all-data/&from=20260605&to=20261202&output=json&filter=statuscode:200",
    "usd_fed_holidays.html": "https://www.federalreserve.gov/aboutthefed/k8.htm",
    "usd_h10_schedule.html": "https://www.federalreserve.gov/releases/h10/",
    "backtest_runs.json": GH + "/actions/workflows/eth_180d_backtest_launcher.yml/runs?per_page=30",
    "backtest_jobs.json": GH + "/actions/runs/40331234871/jobs",
    "backtest_artifacts.json": GH + "/actions/runs/40331234871/artifacts",
    "backtest_artifact.zip": GH + "/actions/artifacts/12654513327/zip",
    **{f"fed_sme_{month}.pdf": NY + f"{month}-2026-sme-results.pdf" for month in ("jun", "jul", "sep", "oct")},
    **{f"usd_h10_{day}.html": f"https://www.federalreserve.gov/releases/h10/{day}/"
       for day in ("20260629", "20260713", "20260908", "20261013")},
}
DOCS = ("2026-14334", "2026-16400", "2026-16979", "2026-22049", "2026-22385")
URLS.update({f"fr_{doc}.txt": f"https://www.govinfo.gov/content/pkg/FR-{day}/html/{doc}.htm"
             for doc, day in zip(DOCS, ("2026-07-15", "2026-08-11", "2026-08-19", "2026-10-28", "2026-11-02"), strict=True)})


def fetch(item):
    name, url = item
    row = {"file": name, "url": url}
    try:
        with urlopen(Request(url, headers={"User-Agent": "ESI-M02-research/1.0"}), timeout=25) as response:
            body = response.read()
            row.update(http=response.status, media_type=response.headers.get_content_type())
        (HERE / "raw" / name).write_bytes(body)
        row.update(bytes=len(body), sha256=sha256(body).hexdigest())
    except OSError as exc:
        row["error"] = str(exc)
        if isinstance(exc, HTTPError):
            row["http"] = exc.code
    row["fetched_at"] = datetime.now(timezone.utc).isoformat()
    print(name, row.get("http"), row.get("bytes", 0), row.get("error", ""), flush=True)
    return row


URLS.update({f"fr_pi_{doc}.pdf": f"https://public-inspection.federalregister.gov/{doc}.pdf"
             for doc in DOCS})


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    manifest = HERE / "evidence_manifest.json"
    prior = {item["file"]: item for item in json.loads(manifest.read_text())} if manifest.exists() else {}
    pending = [(name, url) for name, url in URLS.items() if name not in prior]
    with ThreadPoolExecutor(max_workers=8) as pool:
        for item in pool.map(fetch, pending):
            prior[item["file"]] = item
    manifest.write_text(json.dumps(list(prior.values()), indent=2) + "\n")
