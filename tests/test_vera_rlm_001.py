from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from experiments.vera_rlm_001 import workers
from experiments.vera_rlm_001.contracts import digest
from experiments.vera_rlm_001.verifier import FIXTURE
from experiments.vera_rlm_001.harness import EvidenceError, Limits, open_run
from experiments.vera_rlm_001.workers import FixtureWorker, OllamaWorker, OPTIONS


class ScriptedWorker(FixtureWorker):
    def __init__(self, *responses):
        self.responses = iter(responses)

    def propose(self, context):
        reply = next(self.responses, None)
        if isinstance(reply, BaseException):
            raise reply
        return super().propose(context) if reply is None else reply


class RecursiveHarnessTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "run.sqlite"

    def init(self, limits=None):
        with open_run(self.path, create=True) as run:
            run.initialize(limits or Limits(), FixtureWorker())

    def advance(self, worker=None, steps=64):
        with open_run(self.path) as run:
            run.load()
            state = run.advance(worker or FixtureWorker(), steps)
            return state, run.receipts()

    def test_success_and_compact_context(self):
        self.init()
        state, receipts = self.advance()
        self.assertEqual(state["tasks"]["r"]["result"],
                         {"count": 4, "evidence": ["item-01", "item-04", "item-06", "item-07"]})
        delegated = [row["task"] for row in receipts if row["event"] == "delegated"]
        self.assertEqual(delegated, ["r", "r0", "r1"])
        starts = [row for row in receipts if row["event"] == "worker_started"]
        self.assertEqual([row["task"] for row in starts], ["r00", "r01", "r10", "r11"])
        self.assertEqual(state["calls"], 4)
        config = receipts[0]["configuration"]
        self.assertEqual(config["worker_identity"], FixtureWorker.identity)
        self.assertEqual(config["worker_contract_pin"], FixtureWorker.contract_pin)
        self.assertRegex(config["verifier_contract_pin"], r"^[0-9a-f]{64}$")
        self.assertEqual(config["source_pin"], FIXTURE.pin)
        self.assertTrue(all(row["config_pin"] == digest(config) for row in receipts))
        for row in starts:
            self.assertEqual(row["source_pin"], FIXTURE.pin)
            self.assertEqual(row["tool"], "select_fixture_evidence")
            self.assertEqual(len(row["context"]["records"]), 2)
        self.assertEqual(self.advance(), (state, receipts))

    def test_failure_and_verifier_rejection_retry(self):
        self.init(Limits(attempts=3))
        worker = ScriptedWorker(RuntimeError("private provider configuration"), {"count": 1, "evidence": []})
        state, receipts = self.advance(worker)
        self.assertEqual(state["tasks"]["r"]["status"], "passed")
        self.assertEqual(state["calls"], 6)
        starts = [row for row in receipts if row["event"] == "worker_started" and row["task"] == "r00"]
        self.assertEqual([row["context"]["feedback"] for row in starts],
                         [None, "worker_failed", "verifier_rejected"])
        self.assertNotIn("private provider configuration", json.dumps(receipts))

    def test_retry_limit_and_revoked_reference_fail_closed(self):
        self.init()
        reject = {"count": 1, "evidence": ["item-03"]}
        state, receipts = self.advance(ScriptedWorker(reject, reject))
        self.assertEqual(state["tasks"]["r"]["status"], "failed")
        self.assertEqual(state["calls"], 2)
        rejected = [row for row in receipts if row["event"] == "verifier_rejected"]
        self.assertEqual([row["exhausted"] for row in rejected], [False, True])
        self.assertNotIn("result", state["tasks"]["r"])

    def test_missing_and_oversized_evidence_are_not_accepted(self):
        self.init()
        state, receipts = self.advance(ScriptedWorker({"count": 1}, {"raw": "x" * 2048}))
        self.assertEqual(state["tasks"]["r"]["status"], "failed")
        self.assertEqual([row["event"] for row in receipts if "exhausted" in row],
                         ["verifier_rejected", "invalid_proposal"])

    def test_corrupted_checkpoint_evidence_blocks_resume(self):
        self.init()
        self.advance(steps=3)
        with closing(sqlite3.connect(self.path)) as connection, connection:
            state = json.loads(connection.execute("SELECT body FROM checkpoint").fetchone()[0])
            state["tasks"]["r00"]["result"]["evidence"] = []
            connection.execute("UPDATE checkpoint SET body = ?", (json.dumps(state),))
        with self.assertRaisesRegex(EvidenceError, "invalid accepted evidence"):
            self.advance()

    def edit_checkpoint(self, edit):
        with closing(sqlite3.connect(self.path)) as connection, connection:
            state = json.loads(connection.execute("SELECT body FROM checkpoint").fetchone()[0])
            edit(state)
            connection.execute("UPDATE checkpoint SET body = ?", (json.dumps(state),))

    def test_nonpassed_tasks_reject_planted_results(self):
        self.init()
        self.advance(steps=1)
        for key in ("r", "r0"):
            with self.subTest(task=key):
                self.edit_checkpoint(lambda state: state["tasks"][key].update(result={"count": 0, "evidence": []}))
                with self.assertRaisesRegex(EvidenceError, f"non-passed task carries an accepted result: {key}"):
                    self.advance()
                self.edit_checkpoint(lambda state: state["tasks"][key].pop("result"))

    def test_failed_task_rejects_result_on_terminal_reopen(self):
        self.init(Limits(calls=1))
        state, _ = self.advance(ScriptedWorker({"count": 0, "evidence": []}))
        self.assertEqual(state["tasks"]["r00"]["status"], "failed")
        self.edit_checkpoint(lambda state: state["tasks"]["r00"].update(
            result={"count": 1, "evidence": ["item-01"]}, accepted_call=1))
        with self.assertRaisesRegex(EvidenceError, "non-passed task carries an accepted result: r00"):
            self.advance()

    def test_in_flight_checkpoint_rejects_completed_fields(self):
        self.init()
        with self.assertRaises(KeyboardInterrupt):
            self.advance(ScriptedWorker(KeyboardInterrupt()))
        for field in ("proposal", "result"):
            with self.subTest(field=field):
                self.edit_checkpoint(lambda state: state["in_flight"].update({field: {}}))
                with self.assertRaisesRegex(EvidenceError, "in-flight call carries completed data"):
                    self.advance()
                self.edit_checkpoint(lambda state: state["in_flight"].pop(field))

    def test_interrupted_receipt_rejects_planted_proposal(self):
        self.init()
        with self.assertRaises(KeyboardInterrupt):
            self.advance(ScriptedWorker(KeyboardInterrupt()))
        self.advance(steps=1)
        with closing(sqlite3.connect(self.path)) as connection, connection:
            seq, body = connection.execute("SELECT seq, body FROM receipt ORDER BY seq DESC LIMIT 1").fetchone()
            receipt = json.loads(body)
            self.assertEqual(receipt["event"], "interrupted")
            receipt["proposal"] = {"count": 1, "evidence": ["item-01"]}
            connection.execute("UPDATE receipt SET body = ? WHERE seq = ?", (json.dumps(receipt), seq))
        with self.assertRaisesRegex(EvidenceError, "interrupted receipt carries completed data"):
            self.advance()

    def test_terminal_state_requires_matching_journal_disposition(self):
        self.init()
        self.edit_checkpoint(lambda state: state["tasks"]["r"].update(status="failed"))
        with self.assertRaisesRegex(EvidenceError, "terminal task status disagrees with the journal"):
            self.advance()

    def test_terminal_checkpoint_rejects_an_open_call(self):
        self.init(Limits(calls=1))
        self.advance(ScriptedWorker({"count": 0, "evidence": []}))
        self.edit_checkpoint(lambda state: state.update(in_flight={"task": "r00", "call": 1}))
        with self.assertRaisesRegex(EvidenceError, "terminal checkpoint contains an in-flight call"):
            self.advance()

    def test_v2_checkpoint_requires_a_fresh_run(self):
        self.init()
        self.edit_checkpoint(lambda state: state.update(schema="pan.vera-rlm-001/v2"))
        with self.assertRaisesRegex(EvidenceError, "v2 checkpoint predates record commitments"):
            self.advance()

    def test_missing_receipt_blocks_resume(self):
        self.init()
        self.advance(steps=3)
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute("DELETE FROM receipt WHERE seq = (SELECT MAX(seq) FROM receipt)")
        with self.assertRaisesRegex(EvidenceError, "incomplete or inconsistent receipt journal"):
            self.advance()

    def test_interrupted_call_reopens_and_stays_charged(self):
        self.init()
        with self.assertRaises(KeyboardInterrupt):
            self.advance(ScriptedWorker(KeyboardInterrupt()))
        with open_run(self.path) as run:
            run.load()
            self.assertEqual(run.state["in_flight"], {"task": "r00", "call": 1})
        state, receipts = self.advance()
        self.assertEqual(state["tasks"]["r"]["status"], "passed")
        self.assertEqual(state["calls"], 5)
        interrupted = next(row for row in receipts if row["event"] == "interrupted")
        self.assertEqual(interrupted["call"], 1)

    def test_process_exit_releases_lease_and_preserves_in_flight_call(self):
        self.init()
        script = """
import os
from pathlib import Path
import sys
from experiments.vera_rlm_001.harness import open_run
from experiments.vera_rlm_001.workers import FixtureWorker

class ExitWorker(FixtureWorker):
    def propose(self, context):
        os._exit(17)

with open_run(Path(sys.argv[1])) as run:
    run.load()
    run.advance(ExitWorker())
"""
        result = subprocess.run([sys.executable, "-B", "-c", script, str(self.path)],
                                capture_output=True, timeout=10, check=False)
        self.assertEqual(result.returncode, 17, result.stderr.decode())
        state, receipts = self.advance()
        self.assertEqual(state["tasks"]["r"]["status"], "passed")
        self.assertEqual(state["calls"], 5)
        self.assertIn("interrupted", [row["event"] for row in receipts])

    @patch("experiments.vera_rlm_001.workers._request")
    def test_worker_contract_drift_blocks_same_ollama_model_on_reopen(self, request):
        responses = {
            "/api/tags": {"models": [{"name": "local:2b", "size": 1900000000, "digest": "a" * 64}]},
            "/api/show": {"model_info": {"general.architecture": "fixture"}},
        }
        request.side_effect = lambda path, body=None: responses[path]
        worker_a = OllamaWorker("local:2b")
        with open_run(self.path, create=True) as run:
            run.initialize(Limits(), worker_a)
            before = run.advance(worker_a, steps=2)
            receipts = run.receipts()
        self.assertEqual(before["tasks"]["r00"]["status"], "ready")
        self.assertEqual(before["calls"], 0)

        for name, value in (
            ("SYSTEM_PROMPT", workers.SYSTEM_PROMPT + " Changed rule."),
            ("SCHEMA", {**workers.SCHEMA, "description": "changed protocol shape"}),
            ("OPTIONS", {**workers.OPTIONS, "seed": 42}),
            ("OLLAMA_PROTOCOL", "ollama-chat-json/changed"),
        ):
            with self.subTest(parameter=name), patch.object(workers, name, value):
                worker_b = OllamaWorker("local:2b")
                self.assertEqual(worker_b.identity, worker_a.identity)
                with self.assertRaisesRegex(EvidenceError, "worker behavioral contract differs"):
                    self.advance(worker_b)

        with open_run(self.path) as run:
            run.load()
            self.assertEqual(run.summary(), before)
            self.assertEqual(run.receipts(), receipts)
        self.assertNotIn("/api/chat", [call.args[0] for call in request.call_args_list])

    def test_verifier_contract_drift_blocks_reopen_before_worker_call(self):
        self.init()
        before, receipts = self.advance(steps=2)
        worker = FixtureWorker()
        with patch("experiments.vera_rlm_001.harness.VERIFIER_CONTRACT_PIN", "0" * 64):
            with patch.object(worker, "propose") as propose:
                with self.assertRaisesRegex(EvidenceError, "verifier/harness contract differs"):
                    self.advance(worker)
                propose.assert_not_called()
        with open_run(self.path) as run:
            run.load()
            self.assertEqual(run.summary(), before)
            self.assertEqual(run.receipts(), receipts)

    def test_limits_cannot_change_even_with_a_recomputed_checkpoint_pin(self):
        self.init()
        self.advance(steps=2)
        with closing(sqlite3.connect(self.path)) as connection, connection:
            state = json.loads(connection.execute("SELECT body FROM checkpoint").fetchone()[0])
            initial = json.loads(connection.execute("SELECT body FROM receipt WHERE seq = 1").fetchone()[0])
            state["limits"]["calls"] += 1
            state["config_pin"] = digest({key: state[key] for key in initial["configuration"]})
            connection.execute("UPDATE checkpoint SET body = ?", (json.dumps(state),))
        with self.assertRaisesRegex(EvidenceError, "receipt run configuration differs"):
            self.advance()

    def test_v1_checkpoints_require_a_fresh_run(self):
        self.init()
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute("UPDATE checkpoint SET body = ?",
                               (json.dumps({"schema": "pan.vera-rlm-001/v1"}),))
        with self.assertRaisesRegex(EvidenceError, "v1 checkpoint lacks execution contract pins"):
            self.advance()

    def test_clean_pause_has_identical_receipts(self):
        self.init()
        self.advance(steps=4)
        resumed = self.advance()
        self.path = self.path.with_name("control.sqlite")
        self.init()
        self.assertEqual(resumed, self.advance())

    def test_global_call_budget_stops_remaining_work(self):
        self.init(Limits(calls=1))
        state, receipts = self.advance()
        self.assertEqual(state["tasks"]["r"]["status"], "failed")
        self.assertEqual(state["calls"], 1)
        self.assertIn("budget_exhausted", [row["event"] for row in receipts])

    def test_depth_limit_before_any_worker_call(self):
        self.init(Limits(depth=1))
        state, receipts = self.advance()
        self.assertEqual(state["tasks"]["r"]["status"], "failed")
        self.assertEqual(state["calls"], 0)
        self.assertIn("depth_limit", [row["event"] for row in receipts])

    def test_lease_and_model_identity_are_enforced(self):
        self.init()
        with open_run(self.path), self.assertRaisesRegex(ValueError, "lease unavailable"):
            self.advance()
        other_worker = FixtureWorker()
        other_worker.identity = "other-worker/v1"
        with self.assertRaisesRegex(ValueError, "identity differs"):
            self.advance(other_worker)
        with self.assertRaises(ValueError):
            Limits(calls=13)


class OllamaAdapterTests(unittest.TestCase):
    @patch("experiments.vera_rlm_001.workers._request")
    def test_local_preflight_and_bounded_proposal(self, request):
        request.side_effect = [
            {"models": [{"name": "local:2b", "size": 1900000000, "digest": "a" * 64}]},
            {"model_info": {"general.architecture": "fixture"}},
            {"done": True, "message": {"content": '{"count":1,"evidence":["item-01"]}'}},
        ]
        worker = OllamaWorker("local:2b")
        context = {"records": [{"id": "item-01", "status": "eligible"}]}
        self.assertEqual(worker.propose(context), {"count": 1, "evidence": ["item-01"]})
        self.assertTrue(worker.identity.endswith("a" * 64))
        self.assertEqual([call.args[0] for call in request.call_args_list],
                         ["/api/tags", "/api/show", "/api/chat"])
        body = request.call_args.args[1]
        self.assertEqual(body["options"], OPTIONS)
        self.assertFalse(body["stream"])
        self.assertNotIn("tools", body)

    @patch("experiments.vera_rlm_001.workers._request")
    def test_remote_and_uninstalled_models_are_rejected(self, request):
        with self.assertRaises(ValueError):
            OllamaWorker("service:cloud")
        request.assert_not_called()
        request.return_value = {"models": []}
        with self.assertRaises(ValueError):
            OllamaWorker("local:2b")
        request.side_effect = [
            {"models": [{"name": "local:2b", "size": 200, "digest": "a" * 64}]},
            {"model_info": {"general.architecture": "fixture"}, "remote_host": "remote"},
        ]
        with self.assertRaises(ValueError):
            OllamaWorker("local:2b")
