import io
import json
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from intake import import_packets, Store, digest


class IntakeTest(unittest.TestCase):
    def test_breaking_repeat_and_unverified_clock(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            inbox = root / "inbox"
            inbox.mkdir()
            store = Store(root / "ledger")
            body = b"fixture evidence"
            packet = {"kind": "event", "sha256": digest(body), "metadata": {
                "event_type": "breaking", "event_id": "test",
                "source": "https://example.invalid/release", "source_version": digest(body),
                "release_at": "2026-01-01T00:00:00Z", "release_evidence": "fixture proof",
            }}
            (inbox / "news.payload").write_bytes(body)
            path = inbox / "news.json"
            path.write_text(json.dumps(packet))
            with redirect_stdout(io.StringIO()):
                import_packets(store, inbox)
                import_packets(store, inbox)
            self.assertEqual(len(store.rows("receipts")), 1)
            del packet["metadata"]["release_at"]
            path.write_text(json.dumps(packet))
            with self.assertRaisesRegex(ValueError, "first public timestamp"):
                import_packets(store, inbox)
            packet["sha256"] = "bad"
            path.write_text(json.dumps(packet))
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                import_packets(store, inbox)
