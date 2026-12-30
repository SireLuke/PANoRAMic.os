"""Adversarial controls for one local, fixed SAPADAL task."""
from copy import deepcopy
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import assurance as a
import replay as r

CHILD = """
import json, os, sys
from pathlib import Path
import replay as r
folder, action = Path(sys.argv[1]), sys.argv[2]
if action == 'crash':
    original = r.worker.execute
    expected = r.authorize(r.HERE / 'task.json')['steps'][1]['code']
    def fail_on_second(node, code, limits):
        if r.sha(code) == expected:
            os._exit(73)
        return original(node, code, limits)
    r.worker.execute = fail_on_second
print(json.dumps(r.run(folder, action != 'status')))
"""


@unittest.skipUnless(os.name == "nt", "Windows lease and job objects")
class AssuranceTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.q = self.base / "live"
        self.task = r.authorize(r.HERE / "task.json")

    def process(self, action, code=0):
        result = subprocess.run([sys.executable, "-B", "-c", CHILD, str(self.q), action],
                                cwd=r.HERE, capture_output=True, timeout=35)
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout) if code == 0 else None

    def rows(self):
        return a.read_journal(self.q, self.task["limits"]["quarantine_bytes"])[0]

    def test_identity_restart_and_duplicate_export(self):
        identity = self.process("status")["task_identity"]
        self.process("crash", 73)
        self.assertEqual(self.rows()[-1]["event"], "start")
        status = self.process("status")
        self.assertEqual(status["task_identity"], identity)
        self.assertEqual(self.rows()[-1]["event"], "interrupted")
        self.assertEqual(self.process("status"), status)
        result = self.process("run")
        self.assertEqual((result["execution"], result["task_identity"]), ("complete", identity))
        self.assertEqual(self.process("run"), result)
        evidence = a.verify(self.q, result["head"])
        self.assertEqual(evidence["charges"], {"sapadal_001": 1, "sapadal_002": 2, "sapadal_003": 1})
        self.assertEqual((evidence["task_identity"], evidence["certification"]), (identity, "blocked"))
        with self.assertRaisesRegex(ValueError, "expected head"):
            a.verify(self.q, "0" * 64)

    def test_live_lease_refuses_a_fresh_process_without_charging(self):
        with r.writer(self.q):
            result = subprocess.run([sys.executable, "-B", "-c", CHILD, str(self.q), "run"],
                                    cwd=r.HERE, capture_output=True, timeout=10)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"msvcrt.locking", result.stderr)
            self.assertRegex(result.stderr, rb"(?:PermissionError|OSError): .*Permission denied")
            self.assertEqual(self.rows(), [])
        self.assertEqual(self.process("run")["execution"], "complete")
        self.assertEqual(sum(row["event"] == "start" for row in self.rows()), 3)

    def test_semantically_forged_checkpoint_cannot_skip_work(self):
        r.run(self.q, True)
        rows = self.rows()[:3]
        fake = self.base / "forged"
        fake.mkdir()
        rows[-1].update(output="{}", length=2, sha256=a.sha(b"{}"))
        previous = None
        for i, row in enumerate(rows):
            row["parent"] = previous
            data = json.dumps(row, sort_keys=True).encode()
            previous = a.sha(data)
            (fake / f"{i:04}-{previous}.event").write_bytes(data)
        with patch.object(r.worker, "execute", side_effect=AssertionError):
            result = r.run(fake, True)
        self.assertEqual((result["execution"], result["reason"]), ("stale", "checkpoint differs from pinned reference"))

    def test_invalid_charge_and_duplicate_json_are_refused(self):
        self.process("crash", 73)
        rows = self.rows()
        changed = deepcopy(rows)
        changed[-1]["attempt"] = 2
        with self.assertRaisesRegex(ValueError, "invalid journal charge"):
            a.validate_journal(changed, self.task)
        changed = deepcopy(rows)
        changed[-1]["lease"] = changed[1]["lease"]
        with self.assertRaisesRegex(ValueError, "invalid journal charge"):
            a.validate_journal(changed, self.task)
        changed[-1]["manifest"] = "unknown"
        with self.assertRaisesRegex(ValueError, "invalid journal metadata"):
            a.validate_journal(changed, self.task)
        forged = self.base / "duplicate"
        forged.mkdir()
        body = b'{"event":"start","event":"accepted","parent":null}'
        (forged / f"0000-{a.sha(body)}.event").write_bytes(body)
        with self.assertRaisesRegex(ValueError, "duplicate journal"):
            a.read_journal(forged, self.task["limits"]["quarantine_bytes"])

    def test_worker_output_cap_is_enforced_during_dispatch(self):
        node = shutil.which("node.exe")
        limits = self.task["limits"]
        raw, metrics = r.worker.execute(node, b"process.stdout.write('x'.repeat(65536))", limits)
        self.assertEqual((len(raw), metrics["failure"]), (a.OUTPUT_LIMIT, None))
        raw, metrics = r.worker.execute(node, b"while(process.stdout.write('x'.repeat(32768))){};"
                                            b"process.stdout.on('drain',()=>{while(process.stdout.write('x'.repeat(32768))){};});",
                                        limits)
        self.assertEqual((len(raw), metrics["failure"]), (a.OUTPUT_LIMIT + 1, "output limit"))


if __name__ == "__main__":
    unittest.main()
