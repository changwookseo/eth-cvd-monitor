"""Recheck endpoint access and public historical coverage from the probe manifest."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def probe(item):
    name, saved = item
    result = {"url": saved["url"]}
    try:
        request = Request(saved["url"], headers={"User-Agent": "macro-research/1.0"})
        with urlopen(request, timeout=15) as response:
            body = response.read()
            result.update(http=response.status, final_url=response.url, bytes=len(body))
        if "range" in saved:
            match = re.search(rb"Date Range.{0,150}?(\d{4}-\d{2}-\d{2} to \d{4}-\d{2}-\d{2})", body, re.S)
            result["range"] = match.group(1).decode()
        if "count" in saved:
            rows = json.loads(body)
            result["count"] = len(rows)
            result["first"] = min(datetime.fromtimestamp(row[0], timezone.utc).isoformat() for row in rows)
    except HTTPError as exc:
        result.update(http=exc.code, error_body=exc.read(350).decode(errors="replace"))
    except Exception as exc:
        result["error"] = str(exc)
    result["checked_at"] = datetime.now(timezone.utc).isoformat()
    return name, result


if __name__ == "__main__":
    manifest = json.loads(Path(__file__).with_name("api_probes.json").read_text())
    with ThreadPoolExecutor(max_workers=8) as pool:
        print(json.dumps(dict(pool.map(probe, manifest.items())), indent=2))
