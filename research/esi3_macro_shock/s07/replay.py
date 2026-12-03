"""Rerun the pinned ETH replay using physically truncated measured inputs."""
import csv
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
PIN="519ec3aadc3aa40c81cd29151245de8f49c09241"
SERIES={"binance_spot_daily.csv":"close_available_not_before_utc",
        "binance_futures_daily.csv":"close_available_not_before_utc",
        "binance_oi_daily.csv":"observed_utc","binance_funding_monthly_events.csv":"observed_utc",
        "binance_funding_recent_events.csv":"observed_utc"}


def selection(panel):
    selected={}
    for row in panel:
        if row["join"]["restricted_replay_sha256"]:
            selected[row["event_id"]]=row
    for lower,upper in (("2024-12-02","2025-12-02"),("2025-12-02","2026-06-05"),
                        ("2026-06-05","2026-12-02")):
        group=sorted((r for r in panel if lower<=r["actual_release_at"][:10]<upper
                      and r["event_id"] not in selected),key=lambda r:r["actual_release_at"])
        for r in (group[0],group[-1]):
            selected[r["event_id"]]=r
    return sorted(selected.values(),key=lambda r:r["actual_release_at"])


def prefix(data,boundary,closed_candles):
    csv_in=csv.DictReader(io.StringIO(data.decode()))
    result=io.StringIO()
    writer=csv.DictWriter(result,fieldnames=csv_in.fieldnames)
    writer.writeheader()
    keep=0
    for row in csv_in:
        time=row[boundary[0]]
        # Daily boundary includes the bar available at that instant, event time is strictly earlier.
        if time<boundary[1] or closed_candles and time==boundary[1]:
            writer.writerow(row)
            keep+=1
    return result.getvalue().encode(),keep


def replay(row,archive):
    ident=row["event_id"]
    origin=row["join"]["eth3_origin_day"]
    cutoff=row["join"]["eth3_origin_cutoff"]
    with TemporaryDirectory() as tmp:
        target=Path(tmp)
        shutil.copytree(archive/"research",target/"research")
        root=target/"research/esi3"
        manifest={}
        for name,key in SERIES.items():
            path=root/"data"/name
            details,count=prefix(path.read_bytes(),(key,cutoff),key.startswith("close_"))
            path.write_bytes(details)
            manifest[name]={"sha256":sha256(details).hexdigest(),"retained":count}
        proc=subprocess.run([sys.executable,"research/esi3/esi3_provisional_integration.py",
              "--date",origin,"--skip-historical-signal-audit"],cwd=target,
              stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,check=False,timeout=140)
        result={"id":ident,"origin":origin,"cutoff":cutoff,"exit_code":proc.returncode,
                "inputs":manifest,"static_rules_from_later_pinned_research":True}
        if proc.returncode:
            result["error_tail"]=proc.stderr.decode(errors="replace")[-700:]
            return result
        raw=(root/f"ESI3_ASOF_PROVISIONAL_{origin}.json").read_bytes()
        output=json.loads(raw)
        assert output["available_utc"]==cutoff
        assert output["status"]=="LIMITED_RECONSTRUCTION_EXECUTED"
        path=HERE/"replays"/f"{ident}.json"
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(raw)
        result.update(replay_path=str(path.relative_to(HERE)),sha256=sha256(raw).hexdigest())
        return result


def main():
    panel=json.loads((PARENT/"s02/evidence_panel.json").read_bytes())
    with TemporaryDirectory() as tmp:
        archive=Path(tmp)
        path=archive/"source.tar"
        with path.open("wb") as stream:
            subprocess.run(["git","archive",PIN,"research/esi3"],stdout=stream,check=True)
        with tarfile.open(path) as handle:
            handle.extractall(archive,filter="data")
        with ThreadPoolExecutor(max_workers=4) as executor:
            results=list(executor.map(lambda row:replay(row,archive),selection(panel)))
    (HERE/"replay_manifest.json").write_text(json.dumps({"pin":PIN,"rows":results},indent=2)+"\n")
    print(json.dumps({"attempts":len(results),"successful":sum(r["exit_code"]==0 for r in results),
                      "qualified_as_original":0}))


if __name__=="__main__":
    main()
