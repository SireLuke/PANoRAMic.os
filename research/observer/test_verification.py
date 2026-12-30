"""Offline rejection controls for complete and partial evidence inventories."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import observer as o
import verification as v

HERE = Path(__file__).resolve().parent
REVISION = "2a8ffc5fb440480ae816c139ad669a704c35f709"
TRIALS = dict(A="a" * 32, B="b" * 32, C="c" * 32)


def write(path, value):
    path.write_bytes(o.canonical(value) + b"\n")


class VerifierTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.evidence, self.commitments = self.root / "evidence", self.root / "commitments"
        self.evidence.mkdir()
        self.commitments.mkdir()
        self.inventory = self.root / "inventory.json"
        write(self.inventory, dict(schema=v.SCHEMA, trials=TRIALS, revision=REVISION))
        for condition in TRIALS:
            self.fixture(condition)

    def fixture(self, condition, *, omit_revision=False, turns=20, trial=None, suffix=""):
        trial = trial or TRIALS[condition]
        path = self.evidence / f"{condition}{suffix}.jsonl"
        ledger = o.Ledger(path)
        state = o.Trial(condition, trial)
        meta = dict(schema=o.SCHEMA, condition=condition, trial=trial, model=o.MODEL, digest=o.DIGEST,
                    platform="fixture", python="fixture", stock_ollama_version="fixture", model_size=1,
                    available_ram_bytes=1, disk_free_bytes=1, limits=v.LIMITS)
        if not omit_revision:
            meta["revision"] = REVISION
        raw = o.canonical(dict(model=o.MODEL, done=True, eval_count=40, prompt_eval_count=200,
                               response='{"path":["S","A","D","T"],"cost":11,"message":""}')).decode()
        try:
            ledger.add("start", **meta)
            for _ in range(turns):
                plan = state.plan()
                ledger.add("dispatch", plan=plan)
                ledger.add("response", raw=raw, outcome=o.outcome(state, plan, raw), elapsed_seconds=0.01)
            final = dict(summary=state.summary(), reason="turn_limit", detail=None, peak_job_commit_bytes=1,
                         elapsed_seconds=1.0)
            ledger.add("stop", **final)
            held = dict(condition=condition, trial=trial, events=ledger.index, head=ledger.head)
        finally:
            ledger.close()
        write(self.commitments / f"{condition}{suffix}.json", held)
        write(self.evidence / f"{condition}{suffix}-summary.json", dict(condition=condition, commitment=held, **final))

    def cli(self, *extra, include_inventory=True):
        arguments = [sys.executable, "-B", str(HERE / "pilot.py"), "verify", "--evidence", str(self.evidence),
                     "--commitments", str(self.commitments)]
        if include_inventory:
            arguments.extend(["--inventory", str(self.inventory)])
        return subprocess.run(arguments + list(extra), capture_output=True, text=True, timeout=10)

    def rejected(self, expected, **options):
        result = self.cli(**options)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, "")
        refusal = json.loads(result.stderr)
        self.assertEqual(refusal["status"], "REJECTED")
        self.assertIn(expected, refusal["reason"])

    def swap_fixture(self, condition, **options):
        self.fixture(condition, suffix="-other", **options)
        for root, suffix in ((self.evidence, ".jsonl"), (self.evidence, "-summary.json"), (self.commitments, ".json")):
            (root / f"{condition}{suffix}").write_bytes((root / f"{condition}-other{suffix}").read_bytes())

    def test_complete_and_explicit_partial_are_distinct(self):
        result = self.cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        receipt = json.loads(result.stdout)
        self.assertEqual((receipt["status"], [x["condition"] for x in receipt["trials"]]), ("PASS", ["A", "B", "C"]))
        (self.commitments / "C.json").unlink()
        partial = self.cli("--partial", "A")
        self.assertEqual(partial.returncode, 3, partial.stderr)
        self.assertEqual(json.loads(partial.stdout)["status"], "VERIFIED_PARTIAL")
        self.rejected("missing commitment")

    def test_no_inventory_no_pass(self):
        self.rejected("expected inventory is required", include_inventory=False)

    def test_missing_journal_and_summary(self):
        path = self.evidence / "B.jsonl"
        original = path.read_bytes()
        path.unlink()
        self.rejected("missing journal")
        path.write_bytes(original)
        (self.evidence / "B-summary.json").unlink()
        self.rejected("missing summary")

    def test_malformed_records_are_controlled(self):
        path = self.evidence / "B.jsonl"
        for body in (b"{\n", b"[]\n", b"{\"hash\":0,\"hash\":1}\n", b"\xff\n"):
            with self.subTest(body=body):
                path.write_bytes(body)
                self.rejected("record 0")

    def test_required_field_fails_even_when_chain_matches(self):
        self.swap_fixture("A", omit_revision=True)
        self.rejected("missing fields revision")

    def test_duplicate_and_substituted_trial_identifiers(self):
        write(self.inventory, dict(schema=v.SCHEMA, revision=REVISION, trials=dict(TRIALS, B=TRIALS["A"])))
        self.rejected("duplicate expected trial identifier")
        write(self.inventory, dict(schema=v.SCHEMA, revision=REVISION, trials=TRIALS))
        self.swap_fixture("B", trial=TRIALS["A"])
        self.rejected("differs from expected inventory")

    def test_incorrect_and_malformed_commitments(self):
        path = self.commitments / "C.json"
        value = o.unique_json(path.read_bytes())
        write(path, dict(value, head="0" * 64))
        self.rejected("independent commitment mismatch")
        path.write_bytes(b"[]")
        self.rejected("commitment: expected an object")

    def test_truncated_and_altered_journals(self):
        path = self.evidence / "C.jsonl"
        original = path.read_bytes()
        lines = original.splitlines(keepends=True)
        path.write_bytes(b"".join(lines[:-1]))
        self.rejected("independent commitment mismatch")
        path.write_bytes(original.replace(b'"model_size":1', b'"model_size":2', 1))
        self.rejected("broken ledger chain")

    def test_premature_stop_and_mismatched_summary(self):
        path = self.evidence / "C-summary.json"
        summary = o.unique_json(path.read_bytes())
        write(path, dict(summary, peak_job_commit_bytes=2))
        self.rejected("summary differs from journal")
        write(path, dict(summary, elapsed_seconds=999))
        self.rejected("summary runtime differs from journal")
        self.swap_fixture("C", turns=1)
        self.rejected("incomplete trial")


class OriginalPilotTests(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("PAN_OBSERVER_ORIGINAL_ROOT"), "original journals require approved local custody")
    def test_exact_original_pilot(self):
        root = Path(os.environ["PAN_OBSERVER_ORIGINAL_ROOT"])
        result = v.verify_inventory(root / "PAN-OBSERVER-001A-pilot-evidence",
                                    root / "PAN-OBSERVER-001A-pilot-commitments",
                                    root / "PAN-OBSERVER-001A-R1-expected-inventory.json")
        self.assertEqual((result["status"], result["revision"]), ("PASS", REVISION))
        self.assertEqual([(t["condition"], t["events"]) for t in result["trials"]], [("A", 42), ("B", 42), ("C", 42)])
        self.assertEqual([t["summary"]["correct_turns"] for t in result["trials"]], [0, 0, 0])
