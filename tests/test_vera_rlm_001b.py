"""Archive integrity and negative controls for the independent replay checker."""
from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from experiments.vera_rlm_001.harness import EvidenceError, Limits, open_run

from experiments.vera_rlm_001b.receipt import SANITIZED, load_source
from experiments.vera_rlm_001b.replay import StaleReviewWorker, chain_head, run_replay
from experiments.vera_rlm_001b.verify_replay import fingerprint, verify_replay

LEGACY_EXPORT = SANITIZED.with_name("replay_receipts.json")
EXPORT = SANITIZED.with_name("replay_receipts_v2.json")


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

    def test_legacy_artifact_retains_its_anchored_contracts(self):
        legacy = json.loads(LEGACY_EXPORT.read_bytes())
        self.assertEqual(verify_replay(self.source, legacy), legacy["head"])

    def test_checker_rejects_rehashed_worker_contract_substitution(self):
        self.assert_contract_substitution_refused("worker")

    def test_checker_rejects_rehashed_verifier_contract_substitution(self):
        self.assert_contract_substitution_refused("verifier")

    def assert_contract_substitution_refused(self, contract):
        for filename in (LEGACY_EXPORT, EXPORT):
            altered = json.loads(filename.read_bytes())
            rows = altered["receipts"]
            config = rows[0]["configuration"]
            field = f"{contract}_contract_pin"
            config[field] = altered["final"][field] = "a" * 64
            config_pin = fingerprint(config)
            altered["final"]["config_pin"] = config_pin
            for row in rows:
                row["config_pin"] = config_pin
            altered["interruption"]["head"] = chain_head(rows[:5])
            altered["head"] = chain_head(rows)
            with self.subTest(artifact=filename.name), self.assertRaisesRegex(
                ValueError, f"unexpected canonical {contract} contract pin",
            ):
                verify_replay(self.source, altered)

    def test_source_commitment_changes_on_status_or_identifier_edit(self):
        source = load_source()
        for edited in ((source.records[0][0], "eligible"), ("different-review", "stale")):
            self.assertNotEqual(source.pin, replace(source, records=(edited, *source.records[1:])).pin)

    def test_source_commitment_changes_on_record_insertion_or_removal(self):
        source = load_source()
        self.assertNotEqual(source.pin, replace(source, records=source.records[1:]).pin)
        self.assertNotEqual(source.pin, replace(source, records=source.records + (("new", "stale"),)).pin)

    def test_source_commitment_preserves_order(self):
        source = load_source()
        self.assertNotEqual(source.pin, replace(source, records=source.records[::-1]).pin)

    def test_source_drift_blocks_resume_before_worker_call(self):
        source = load_source()
        altered = replace(source, records=((source.records[0][0], "eligible"), *source.records[1:]))
        self.assertEqual(altered.adapter_pin, source.adapter_pin)
        self.assertEqual(altered.provenance_pin, source.provenance_pin)
        worker = StaleReviewWorker()
        with TemporaryDirectory() as directory:
            database = Path(directory) / "drift.sqlite"
            with open_run(database, create=True, source=source) as run:
                run.initialize(Limits(), worker)
                before = run.advance(worker, steps=1)
                journal = run.receipts()
            with open_run(database, source=altered) as run, patch.object(worker, "propose") as propose:
                with self.assertRaisesRegex(EvidenceError, "checkpoint source or source fingerprint differs"):
                    run.load()
                    run.advance(worker)
                propose.assert_not_called()
            with open_run(database, source=source) as run:
                run.load()
                self.assertEqual(run.summary(), before)
                self.assertEqual(run.receipts(), journal)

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
