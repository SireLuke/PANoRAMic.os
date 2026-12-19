"""Archive integrity and negative controls for the independent replay checker."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from experiments.vera_rlm_001b.receipt import SANITIZED, load_source
from experiments.vera_rlm_001b.replay import chain_head, run_replay
from experiments.vera_rlm_001b.verify_replay import verify_replay

EXPORT = SANITIZED.with_name("replay_receipts.json")


class VeraReceiptReplayTests(unittest.TestCase):
    def setUp(self):
        self.before = SANITIZED.read_bytes()
        self.source = json.loads(self.before)
        self.archived = json.loads(EXPORT.read_bytes())

    def test_real_process_restart_reproduces_archived_replay(self):
        with TemporaryDirectory() as directory:
            actual = run_replay(Path(directory) / "replay.sqlite")
        self.assertEqual(verify_replay(self.source, actual), actual["head"])
        self.assertEqual(actual, self.archived)
        self.assertEqual(SANITIZED.read_bytes(), self.before)

    def test_checker_rejects_a_rehashed_acceptance(self):
        altered = deepcopy(self.archived)
        altered["receipts"][7]["event"] = "worker_accepted"
        altered["head"] = chain_head(altered["receipts"])
        with self.assertRaisesRegex(ValueError, "unexpected event order.*acceptance"):
            verify_replay(self.source, altered)

    def test_checker_rejects_an_uncharged_interruption(self):
        altered = deepcopy(self.archived)
        altered["interruption"]["calls"] = 1
        with self.assertRaisesRegex(ValueError, "durable interruption checkpoint differs"):
            verify_replay(self.source, altered)

    def test_checker_rejects_a_missing_receipt(self):
        altered = deepcopy(self.archived)
        del altered["receipts"][5]
        altered["head"] = chain_head(altered["receipts"])
        with self.assertRaisesRegex(ValueError, "unexpected event order"):
            verify_replay(self.source, altered)

    def test_adapter_refuses_a_changed_projection(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "changed.json"
            for field, value, error in (
                ("review_revision", 2, "non-stale"),
                ("previous", "0" * 64, "fingerprint differs"),
            ):
                path.write_text(json.dumps({**self.source, field: value}), encoding="utf-8")
                with self.subTest(field=field), self.assertRaisesRegex(ValueError, error):
                    load_source(path)
