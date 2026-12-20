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
    CLAIMS, NAMES, TARGET, canonical, check_chain, digest, inspect, expected_patch, verify_export,
)
from experiments.vera_rlm_002.proposal import Rejected, parse_submission
from experiments.vera_rlm_002.runner import advance, compile_patch
from experiments.vera_rlm_002.worker import LocalWorker

ROOT = Path(__file__).resolve().parents[1]


class MockWorker:
    identity = {"model": "fixture", "model_digest": "f" * 64, "model_bytes": 1,
                "worker_contract_pin": "a" * 64, "claims": CLAIMS}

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
        return parse_submission(canonical(self.proposal), {"elapsed_ms": 1, "prompt_tokens": 60, "output_tokens": 42})


class DuplicateWorker(MockWorker):
    def propose(self):
        return parse_submission(
            '{"links":{"research-gate":"skills/research-gate/SKILL.md","research-gate":"private-example"}}',
            {"elapsed_ms": 1, "prompt_tokens": 60, "output_tokens": 42},
        )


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
from experiments.vera_rlm_002.proposal import Rejected, parse_submission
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

    def test_rejected_proposal_keeps_safe_reasons_and_withholds_unapproved_text(self):
        links = {name: f"skills/{name}/SKILL.md" for name in NAMES}
        links["research-gate"] = "private-example"
        links["state-handoff"] = "skills/ensemble-eval/SKILL.md"
        del links["literature-intake"]
        result = advance(ROOT, self.db, MockWorker({"links": links, "private-field": "private-example"}))
        result_text = canonical(result)
        self.assertNotIn("private-example", result_text)
        self.assertNotIn("private-field", result_text)
        detail = result["receipts"][-1]["data"]
        self.assertEqual(detail["issues"], [
            {"field": "other", "kind": "unknown-field"},
            {"field": "research-gate", "kind": "target-withheld"},
            {"field": "state-handoff", "kind": "wrong-approved-target"},
            {"field": "literature-intake", "kind": "missing-link"},
        ])
        self.assertRegex(detail["raw"]["sha256"], r"^[0-9a-f]{64}$")
        self.assertEqual(verify_export(ROOT, result)["state"], "rejected")

    def test_duplicate_receipt_is_canonical_conflict_evidence(self):
        result = advance(ROOT, self.db, DuplicateWorker())
        self.assertNotIn("private-example", canonical(result))
        detail = result["receipts"][-1]["data"]
        self.assertEqual(detail["code"], "duplicate-keys")
        self.assertEqual(detail["issues"], [
            {"scope": "links", "field": "research-gate", "kind": "duplicate-conflicting",
             "occurrences": 2, "groups": 1},
        ])
        self.assertEqual(verify_export(ROOT, result)["code"], "duplicate-keys")

    def test_identical_duplicates_are_also_rejected_and_unknown_keys_are_redacted(self):
        for raw, kind in (
            ('{"secret-key":{"a":1,"b":2},"secret-key":{"b":2,"a":1}}', "duplicate-identical"),
            ('{"secret-key":{},"secret-key":[]}', "duplicate-conflicting"),
        ):
            with self.subTest(kind=kind), self.assertRaises(Rejected) as error:
                parse_submission(raw, {})
            self.assertEqual(error.exception.details["issues"], [
                {"scope": "root", "field": "other", "kind": kind, "occurrences": 2, "groups": 1},
            ])

    def test_invalid_json_keeps_fingerprint_without_raw_text(self):
        with self.assertRaises(Rejected) as error:
            parse_submission('private-example', {})
        details = error.exception.details
        self.assertEqual(details["code"], "invalid-json")
        self.assertEqual(details["raw"]["bytes"], 15)
        self.assertNotIn("private-example", canonical(details))

    def test_v2_marks_claims_and_keeps_deterministic_artifact_after_reopen(self):
        result = advance(ROOT, self.db, MockWorker())
        other = self.db.with_name("repeat.sqlite")
        self.assertEqual(result, advance(ROOT, other, MockWorker()))
        self.assertEqual(result, advance(ROOT, self.db, MockWorker()))
        self.assertEqual(result["receipts"][2]["data"]["claims"], CLAIMS)
        self.assertEqual(result["micro_signature"]["contributors"][1]["basis"], "self-reported")
        modified = result["receipts"][3]
        self.assertRegex(modified["data"]["raw"]["sha256"], r"^[0-9a-f]{64}$")
        self.assertEqual(verify_export(ROOT, result)["relative_links"], 5)

    def test_new_artifacts_replay_and_duplicate_export_matches_fixture(self):
        evidence = ROOT / "experiments/vera_rlm_002/evidence"
        duplicate = json.loads((evidence / "duplicate-conflict-v2.json").read_bytes())
        self.assertEqual(duplicate, advance(ROOT, self.db, DuplicateWorker()))
        for name in ("qwen-receipt-v2.json", "duplicate-conflict-v2.json"):
            command = [sys.executable, "-I", "-B", str(evidence.parent / "checker.py"),
                       "--repo", str(ROOT), "--verify", str(evidence / name)]
            result = subprocess.run(command, capture_output=True, timeout=10, check=False)
            self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_checker_refuses_invented_authentication_after_rehash(self):
        result = deepcopy(advance(ROOT, self.db, MockWorker()))
        result["receipts"][2]["data"]["claims"]["model_digest"] = "authenticated"
        previous = "0" * 64
        for row in result["receipts"]:
            row["previous"] = previous
            previous = row["hash"] = digest({key: value for key, value in row.items() if key != "hash"})
        result["head"] = check_chain(result["receipts"])
        with self.assertRaisesRegex(ValueError, "explicitly self-reported"):
            verify_export(ROOT, result)

    def test_action_refs_are_immutable_and_archived_interfaces_differ(self):
        yml = (ROOT / ".github/workflows/vera-rlm-002.yml").read_text(encoding="utf-8")
        for action in ("checkout", "setup-python"):
            self.assertRegex(yml, rf"uses: actions/{action}@[0-9a-f]{{40}} ")
        evidence = ROOT / "experiments/vera_rlm_002/evidence"
        for name in ("qwen", "phi"):
            def pin(path):
                return json.loads(path.read_bytes())["receipts"][2]["data"]["worker_contract_pin"]
            self.assertNotEqual(pin(evidence / f"initial-{name}.json"), pin(evidence / f"{name}.json"))

    def test_model_scope_has_no_arbitrary_provider(self):
        with self.assertRaisesRegex(ValueError, "approved"):
            LocalWorker("unapproved:cloud")
        before = inspect(ROOT)
        self.assertEqual(compile_patch(before, MockWorker().proposal), expected_patch(before))
