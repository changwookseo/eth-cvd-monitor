"""Verify the hosted intake-to-maturity path using isolated evidence."""
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from intake import Store, digest, import_packets


class MaturityIntakeTest(unittest.TestCase):
    def test_verified_packets_wait_until_their_original_targets_mature(self):
        with TemporaryDirectory() as root, redirect_stdout(io.StringIO()):
            inbox = Path(root)
            store = Store(inbox / "ledger")
            reset = datetime(2026, 12, 2, tzinfo=timezone.utc)
            origin = reset.isoformat()
            generated = (reset + timedelta(minutes=10)).isoformat()
            published = (reset + timedelta(minutes=12)).isoformat()
            horizons = (1, 3, 7, 10, 30)
            targets = [
                {"target_id": "A", "definition_id": "fixture", "horizon_days": days,
                 "end_at": (reset + timedelta(days=days)).isoformat()}
                for days in horizons
            ]

            def packet(name, kind, metadata):
                body = json.dumps({"fixture_only": name}).encode()
                (inbox / (name + ".payload")).write_bytes(body)
                (inbox / (name + ".json")).write_text(json.dumps(
                    {"kind": kind, "sha256": digest(body), "metadata": metadata}))

            evidence = {"source": "https://example.invalid", "source_version": "fixture"}
            packet("forecast", "forecast", evidence | {
                "origin_at": origin, "input_cutoff_at": origin, "generated_at": generated,
                "published_at": published, "publication_evidence": "fixture",
                "source_commit": "fixture", "provenance": "original",
                "original_qualification_evidence": "fixture", "targets": targets,
            })
            first_seen = reset + timedelta(minutes=15)
            with patch("intake.now", return_value=first_seen):
                import_packets(store, inbox)
            forecast, = store.rows("receipts")
            self.assertEqual(forecast["first_seen_at"], first_seen.isoformat())
            summary = store.seal(first_seen)
            self.assertEqual({item["state"] for item in summary["unlinked_targets"]}, {"not_mature"})
            self.assertEqual(len(summary["unlinked_targets"]), 5)
            for target in targets:
                days = target["horizon_days"]
                maturity = reset + timedelta(days=days)
                packet(str(days), "outcome", evidence | target | {
                    "forecast_id": forecast["id"], "label_evidence": "fixture",
                    "label": True, "label_available_at": target["end_at"],
                })
                with patch("intake.now", return_value=maturity):
                    import_packets(store, inbox)
                links = store.seal(maturity)["outcome_links"]
                self.assertEqual({link["horizon_days"] for link in links}, {h for h in horizons if h <= days})
                self.assertTrue(all(link["forecast_id"] == forecast["id"] for link in links))
            store.audit()
