"""Portable verification and Windows-native integration for bounded v2 stores."""
from copy import deepcopy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from assurance import PIN, sha, task_identity, verify as verify_v1
from continuity_v2 import AnchoredReplay, protocol_pin, verify
import protocol
import replay


class OfflineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "journal"
        self.folder.mkdir()
        self.expected = dict(run="2" * 64, environment=dict(
            {key: "1" * 64 for key in protocol.HASH_FIELDS}, python="test", platform="test"))
        self.anchor = protocol.Anchor.provision(self.root / "anchor.db", self.expected["run"])
        self.policy = AnchoredReplay(self.expected, self.anchor)
        self.accepted = dict(schema=protocol.SCHEMA, event="accepted", run=self.expected["run"],
                             parent=None, manifest=PIN, utc="2025-01-01T00:00:00.000000Z",
                             certification="blocked", request=self.policy.task,
                             environment=self.expected["environment"], review=dict(review_queue=[], objections=[]),
                             task_identity=task_identity(self.policy.task))

    def start(self, parent):
        return dict(schema=protocol.SCHEMA, event="start", run=self.expected["run"],
                    parent=parent, manifest=PIN, utc="2025-01-01T00:00:01.000000Z",
                    certification="blocked", step="sapadal_001", attempt=1, lease="a" * 32)

    def test_canonical_golden(self):
        data = protocol.canonical({"z": 1, "a": "é"})
        self.assertEqual(sha(data), "bdaaed8510fdebb4081836db14db14ab8d013bb70275a9794d841dd4d98bc06c")
        for tag, alternate in [("utf16", data.decode().encode("utf-16")), ("bom", b"\xef\xbb\xbf" + data),
                               ("whitespace", data + b"\n"), ("order", b'{"z":1,"a":"\\u00e9"}'),
                               ("duplicate", b'{"a":1,"a":2}'), ("nonfinite", b'{"a":NaN}')]:
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                protocol.decode(alternate)

    def test_metadata_and_pins(self):
        for patch_fields in (dict(utc="invalid"), dict(utc="2999-01-01T00:00:00.000000Z"),
                             dict(environment={}), dict(run="3" * 64), dict(extra=True)):
            with self.subTest(patch_fields=patch_fields), self.assertRaises(ValueError):
                protocol.validate_v2([dict(self.accepted, **patch_fields)], self.policy.task, self.expected)
        for change in (dict(seconds=-1), dict(peak_job_bytes=2**40), dict(exit_code=4),
                       dict(seconds=20), dict(seconds=True)):
            metrics = dict(dict(seconds=0.25, peak_job_bytes=100, exit_code=0, failure=None), **change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                protocol.outcome_metrics(dict(metrics=metrics, event="checkpoint"), self.policy.task["limits"])

    def test_rollback_and_coherent_fork_refused(self):
        journal = self.policy.open(self.folder)
        journal.append("accepted", **{key: self.accepted[key] for key in protocol.EVENT_FIELDS["accepted"]})
        journal.append("start", step="sapadal_001", attempt=1, lease="a" * 32)
        prefix, tail = sorted(self.folder.glob("*.event"))
        empty = self.root / "empty"
        empty.mkdir()
        with self.assertRaisesRegex(ValueError, "rolled back"):
            self.policy.open(empty)
        fork = self.root / "fork"
        fork.mkdir()
        (fork / prefix.name).write_bytes(prefix.read_bytes())
        with self.assertRaisesRegex(ValueError, "rolled back"):
            self.policy.open(fork)
        data = protocol.canonical(dict(protocol.decode(tail.read_bytes()), lease="b" * 32))
        (fork / f"0001-{sha(data)}.event").write_bytes(data)
        with self.assertRaisesRegex(ValueError, "forked"):
            self.policy.open(fork)

    def test_anchor_interruption_boundaries(self):
        for stage in ("before_prepare", "after_prepare", "after_publish"):
            with self.subTest(stage=stage):
                folder = self.root / stage
                folder.mkdir()
                anchor = protocol.Anchor.provision(self.root / (stage + ".db"), self.expected["run"])
                policy = AnchoredReplay(self.expected, anchor)
                journal = policy.open(folder)
                update = anchor.update

                def interrupt(before, after):
                    if stage == "before_prepare" or stage == "after_publish" and after[2] is None:
                        raise OSError("simulated interruption")
                    update(before, after)

                publish = patch.object(journal, "publish", side_effect=OSError("simulated interruption"))
                writer = publish if stage == "after_prepare" else patch.object(anchor, "update", interrupt)
                with writer, self.assertRaisesRegex(OSError, "simulated interruption"):
                    journal.append("accepted", **{key: self.accepted[key] for key in protocol.EVENT_FIELDS["accepted"]})
                resumed = policy.open(folder)
                count, head, pending = anchor.read()
                self.assertIsNone(pending)
                self.assertEqual((count, head), (len(resumed.events), resumed.head))
                self.assertEqual(count, 0 if stage == "before_prepare" else 1)
                self.assertEqual(len(list(folder.glob("*.abandoned"))), 1 if stage == "before_prepare" else 0)

    def test_prepared_event_missing_fails_closed(self):
        self.anchor.update((0, None, None), (0, None, "a" * 64))
        with self.assertRaisesRegex(ValueError, "prepared event missing"):
            self.policy.open(self.folder)

    def test_unknown_entry_and_budget(self):
        (self.folder / "0000.EVENT").write_bytes(b"x")
        with self.assertRaisesRegex(ValueError, "unexpected"):
            self.policy.open(self.folder)
        other = self.root / "crowded"
        other.mkdir()
        for index in range(protocol.MAX_FILES + 1):
            (other / f"{index:064x}.abandoned").touch()
        with self.assertRaisesRegex(ValueError, "entry limit"):
            self.policy.open(other)

    def test_anchor_cas(self):
        self.anchor.update((0, None, None), (0, None, "b" * 64))
        with self.assertRaisesRegex(ValueError, "changed concurrently"):
            self.anchor.update((0, None, None), (0, None, "c" * 64))

    def test_legacy_evidence(self):
        head = "afa9f78dc18fdcc59c5cfd274e04cd68d803dcfd3e760e5566122404fb11d17e"
        archived = replay.HERE / "assurance-evidence" / "journal"
        self.assertEqual(verify_v1(archived, head)["event_count"], 9)


@unittest.skipUnless(os.name == "nt", "Windows job and writer lock")
class WindowsTests(unittest.TestCase):
    def test_real_process_exit_after_prepare(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder, anchor_path, expectations = root / "journal", root / "anchor.db", root / "pins.json"
            task = replay.authorize(replay.HERE / "task.json")
            expected = dict(run="4" * 64, environment=dict(replay.snapshot(task)[1], protocol=protocol_pin()))
            expectations.write_bytes(protocol.canonical(expected))
            anchor = protocol.Anchor.provision(anchor_path, expected["run"])
            child = """
import os, sys
from pathlib import Path
import protocol, replay
from continuity_v2 import AnchoredReplay, RuntimeJournal, read_packet
folder, db, pins = map(Path, sys.argv[1:])
expected = read_packet(pins)
original = RuntimeJournal.publish
def crash(self, path):
    if len(self.events) == 1:
        os._exit(74)
    return original(self, path)
RuntimeJournal.publish = crash
replay.run(folder, True, anchored=AnchoredReplay(expected, protocol.Anchor(db, expected['run'])))
"""
            process = subprocess.run([sys.executable, "-B", "-c", child, str(folder), str(anchor_path),
                                      str(expectations)], cwd=replay.HERE, timeout=40, capture_output=True)
            self.assertEqual(process.returncode, 74, process.stderr)
            count, _, pending = anchor.read()
            self.assertEqual(count, 1)
            self.assertTrue(pending)
            result = replay.run(folder, True, anchored=AnchoredReplay(expected, anchor))
            count, head, pending = anchor.read()
            self.assertIsNone(pending)
            self.assertEqual(result["head"], head)
            receipt = verify(folder, expected, dict(run=expected["run"], count=count, head=head))
            self.assertEqual(receipt["charges"], dict(sapadal_001=2, sapadal_002=1, sapadal_003=1))

    def test_real_process_exit_resume_and_historical_validity(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder, anchor_path, expectations = root / "journal", root / "anchor.db", root / "pins.json"
            task = replay.authorize(replay.HERE / "task.json")
            node, env, inputs = replay.snapshot(task)
            expected = dict(run="3" * 64, environment=dict(env, protocol=protocol_pin()))
            expectations.write_bytes(protocol.canonical(expected))
            anchor = protocol.Anchor.provision(anchor_path, expected["run"])
            policy = AnchoredReplay(expected, anchor)
            child = """
import os, sys
from pathlib import Path
import protocol, replay
from continuity_v2 import AnchoredReplay, read_packet
folder, db, pins = map(Path, sys.argv[1:])
expected = read_packet(pins)
real = replay.worker.execute
def crash(node, code, limits):
    if replay.sha(code) == replay.authorize(replay.HERE / 'task.json')['steps'][1]['code']:
        os._exit(73)
    return real(node, code, limits)
replay.worker.execute = crash
replay.run(folder, True, anchored=AnchoredReplay(expected, protocol.Anchor(db, expected['run'])))
"""
            process = subprocess.run([sys.executable, "-B", "-c", child, str(folder), str(anchor_path),
                                      str(expectations)], cwd=replay.HERE, timeout=40, capture_output=True)
            self.assertEqual(process.returncode, 73, process.stderr)
            result = replay.run(folder, True, anchored=policy)
            self.assertEqual(result["execution"], "complete")
            count, head, pending = anchor.read()
            self.assertIsNone(pending)
            commitment = dict(run=expected["run"], head=head, count=count)
            receipt = verify(folder, expected, commitment)
            self.assertEqual(receipt["charges"], dict(sapadal_001=1, sapadal_002=2, sapadal_003=1))
            self.assertEqual(receipt["execution_attestation"], "unestablished")
            held = root / "held.json"
            held.write_bytes(protocol.canonical(commitment))
            cli = subprocess.run([sys.executable, "-I", "-B", str(replay.HERE / "continuity_v2.py"),
                                  "verify", "--journal", str(folder), "--expectations", str(expectations),
                                  "--held-commitment", str(held)], cwd=root, timeout=20, capture_output=True)
            self.assertEqual(cli.returncode, 0, cli.stderr)
            self.assertEqual(json.loads(cli.stdout), receipt)
            mismatch = deepcopy(expected)
            mismatch["environment"]["worker"] = "0" * 64
            with self.assertRaisesRegex(ValueError, "independent expectations"):
                verify(folder, mismatch, commitment)
            with patch.object(replay, "snapshot", return_value=(node, dict(env, worker="0" * 64), inputs)), \
                    patch.object(replay.worker, "execute", side_effect=AssertionError):
                result = replay.run(folder, True, anchored=policy)
                self.assertEqual((result["execution"], result["current_execution_eligibility"]),
                                 ("complete", "blocked"))
            self.assertEqual(receipt, verify(folder, expected, commitment))


if __name__ == "__main__":
    unittest.main()
