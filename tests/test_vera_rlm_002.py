from contextlib import closing
from copy import deepcopy
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from experiments.vera_rlm_002.checker import (
    NAMES, TARGET, check_chain, digest, inspect, expected_patch, verify_export,
)
from experiments.vera_rlm_002.runner import advance, compile_patch
from experiments.vera_rlm_002.worker import LocalWorker

ROOT = Path(__file__).resolve().parents[1]


class MockWorker:
    identity = {"model": "fixture", "model_digest": "f" * 64, "model_bytes": 1,
                "worker_contract_pin": "a" * 64}

    def __init__(self, proposal=None, interrupt=False):
        self.proposal = proposal if proposal is not None else {
            "links": {name: f"skills/{name}/SKILL.md" for name in NAMES}
        }
        self.interrupt = interrupt
        self.calls = 0

    def propose(self):
        self.calls += 1
        if self.interrupt:
            raise KeyboardInterrupt
        return self.proposal, {"elapsed_ms": 1, "prompt_tokens": 60, "output_tokens": 42}


class EngineeringGateTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db = Path(directory.name) / "run.sqlite"

    def test_full_run_verifies_without_changing_checkout(self):
        path = ROOT / TARGET
        before = path.read_bytes()
        worker = MockWorker()
        record = advance(ROOT, self.db, worker)
        self.assertEqual(record["receipts"][-1]["event"], "approval_requested")
        self.assertEqual(record["micro_signature"]["verification"]["approval"], "pending_human_review")
        self.assertEqual(verify_export(ROOT, record)["relative_links"], 5)
        schema = json.loads((ROOT / "experiments/vera_rlm_002/micro_signature.schema.json").read_bytes())
        self.assertEqual(set(record["micro_signature"]), set(schema["required"]))
        self.assertEqual(worker.calls, 1)
        self.assertEqual(path.read_bytes(), before)

    def test_interrupted_work_is_charged_and_resumes_once(self):
        with self.assertRaises(KeyboardInterrupt):
            advance(ROOT, self.db, MockWorker(interrupt=True))
        worker = MockWorker()
        result = advance(ROOT, self.db, worker)
        self.assertEqual([r["event"] for r in result["receipts"]], [
            "inspected", "planned", "worker_started", "interrupted", "worker_started",
            "modified", "tested", "verified", "approval_requested",
        ])
        self.assertEqual(worker.calls, 1)
        self.assertEqual(advance(ROOT, self.db, worker), result)
        self.assertEqual(worker.calls, 1)
        verify_export(ROOT, result)

    def test_hard_process_exit_preserves_charged_attempt(self):
        script = """
import os
from pathlib import Path
import sys
from experiments.vera_rlm_002.runner import advance
from tests.test_vera_rlm_002 import MockWorker

class ExitingWorker(MockWorker):
    def propose(self):
        os._exit(17)

advance(Path(sys.argv[1]), Path(sys.argv[2]), ExitingWorker())
"""
        process = subprocess.run([sys.executable, "-B", "-c", script, str(ROOT), str(self.db)],
                                 cwd=ROOT, capture_output=True, timeout=10, check=False)
        self.assertEqual(process.returncode, 17, process.stderr.decode())
        completed = advance(ROOT, self.db, MockWorker())
        interrupted = next(r for r in completed["receipts"] if r["event"] == "interrupted")
        self.assertEqual(interrupted["data"]["attempt"], 1)
        verify_export(ROOT, completed)

    def test_failed_allowlisted_test_stops_without_approval_request(self):
        with patch("experiments.vera_rlm_002.runner.run_tests",
                   return_value={"exit": 1, "diagnostic": "fixture failure"}):
            result = advance(ROOT, self.db, MockWorker())
        self.assertEqual(result["receipts"][-1]["event"], "test_failed")
        self.assertNotIn("micro_signature", result)

    def test_two_lost_calls_exhaust_the_budget(self):
        for _ in range(2):
            with self.assertRaises(KeyboardInterrupt):
                advance(ROOT, self.db, MockWorker(interrupt=True))
        worker = MockWorker()
        result = advance(ROOT, self.db, worker)
        self.assertEqual(result["receipts"][-1]["event"], "attempts_exhausted")
        self.assertEqual(worker.calls, 0)

    def test_unauthorized_proposal_stops_before_tests(self):
        worker = MockWorker({"links": {"research-gate": "../outside"}, "execute": True})
        result = advance(ROOT, self.db, worker)
        self.assertEqual(result["receipts"][-1]["event"], "worker_failed")
        self.assertNotIn("micro_signature", result)
        self.assertNotIn("tested", [row["event"] for row in result["receipts"]])

    def test_scope_rejects_unpinned_repo_and_database_inside_checkout(self):
        with self.assertRaises(OSError):
            inspect(self.db.parent)
        with self.assertRaisesRegex(ValueError, "outside"):
            advance(ROOT, ROOT / "unused.sqlite", MockWorker())

    def test_worker_identity_drift_blocks_reopen(self):
        advance(ROOT, self.db, MockWorker(), steps=3)
        worker = MockWorker()
        worker.identity = {**worker.identity, "worker_contract_pin": "1" * 64}
        with self.assertRaisesRegex(ValueError, "saved model or worker contract differs"):
            advance(ROOT, self.db, worker)
        self.assertEqual(worker.calls, 0)

    def test_damaged_journal_fails_closed(self):
        advance(ROOT, self.db, MockWorker(), steps=1)
        with closing(sqlite3.connect(self.db)) as conn, conn:
            row = json.loads(conn.execute("SELECT body FROM receipt WHERE seq = 1").fetchone()[0])
            row["data"]["revision"] = "0" * 40
            conn.execute("UPDATE receipt SET body = ?", (json.dumps(row),))
        with self.assertRaisesRegex(ValueError, "fingerprint differs"):
            advance(ROOT, self.db, MockWorker())

    def test_checker_rejects_credit_changed_after_rehash(self):
        record = deepcopy(advance(ROOT, self.db, MockWorker()))
        record["micro_signature"]["contributors"].clear()
        with self.assertRaisesRegex(ValueError, "provenance fields differ"):
            verify_export(ROOT, record)

    def test_checker_refuses_untrue_test_receipt_after_consistent_rehash(self):
        record = deepcopy(advance(ROOT, self.db, MockWorker()))
        tested = next(row for row in record["receipts"] if row["event"] == "tested")
        tested["data"]["observed"]["relative_links"] = 4
        pin = "0" * 64
        for row in record["receipts"]:
            row["previous"] = pin
            pin = row["hash"] = digest({key: value for key, value in row.items() if key != "hash"})
        record["head"] = check_chain(record["receipts"])
        with self.assertRaisesRegex(ValueError, "test receipt disagrees"):
            verify_export(ROOT, record)

    def test_model_scope_has_no_arbitrary_provider(self):
        with self.assertRaisesRegex(ValueError, "approved"):
            LocalWorker("unapproved:cloud")
        before = inspect(ROOT)
        self.assertEqual(compile_patch(before, MockWorker().proposal), expected_patch(before))
