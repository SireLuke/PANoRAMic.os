"""Temporary test stores only. Run with python -B test_replay.py -v on Windows x64."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import replay as r


@unittest.skipUnless(os.name == "nt", "Windows lease and job objects")
class ReplayTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.q = self.base / "q"
        self.task = r.authorize(r.HERE / "task.json")
        self.cap = self.task["limits"]["quarantine_bytes"]

    def events(self):
        return r.Journal(self.q, self.cap).events

    def test_crash_stale_lease_and_restart(self):
        # Real process exit during the second attempt dispatch, after one durable result.
        script = """
import os, sys, replay as r
real = r.worker.execute
def crash(node, code, limits):
    if r.sha(code) == r.authorize(r.HERE / 'task.json')['steps'][1]['code']:
        os._exit(73)
    return real(node, code, limits)
r.worker.execute = crash
r.run(r.Path(sys.argv[1]), True)
"""
        child = subprocess.run([sys.executable, "-B", "-c", script, str(self.q)],
                               cwd=r.HERE, timeout=30)
        self.assertEqual(child.returncode, 73)
        self.assertEqual(self.events()[-1]["event"], "start")
        self.assertEqual(r.run(self.q, True)["execution"], "complete")
        events = self.events()
        self.assertEqual([x["step"] for x in events if x["event"] == "interrupted"], ["sapadal_002"])
        self.assertEqual([x["attempt"] for x in events if x["event"] == "start"], [1, 1, 2, 1])
        self.assertEqual(sum(x["event"] == "checkpoint" for x in events), 3)

    def test_live_writer_exclusion(self):
        with r.writer(self.q), self.assertRaises(OSError):
            r.run(self.q, True)

    def test_duplicate_and_unavailable(self):
        result = r.run(self.q, True)
        self.assertEqual(result["execution"], "complete")
        self.assertEqual(result["certification"], "blocked")
        self.assertIn("unavailable", [x["state"] for x in result["review_queue"]])
        with patch.object(r.worker, "execute", side_effect=AssertionError):
            self.assertEqual(r.run(self.q, True), result)

    def test_recusal_objection_and_no_replacement(self):
        ledger = json.loads((r.HERE / "obstructions.json").read_bytes())
        ledger["review_queue"] = [dict(bench="example", state="recused", scope="pilot")]
        ledger["objections"] = ["check source independence"]
        real = Path.read_bytes
        def fixture(p):
            return json.dumps(ledger).encode() if p.name == "obstructions.json" else real(p)
        with patch.object(Path, "read_bytes", fixture):
            result = r.run(self.q, True)
        self.assertEqual((result["execution"], result["certification"]), ("complete", "blocked"))
        self.assertEqual(result["review_queue"], ledger["review_queue"])
        self.assertEqual(r.run(self.q)["certification"], "blocked")
        self.assertEqual(self.events()[0]["review"]["objections"], ledger["objections"])
        self.assertEqual(self.events()[-1]["event"], "review_change")

    def test_unauthorized_even_if_well_formed(self):
        invalid = self.base / "task.json"
        for body in ["{", json.dumps({**self.task, "authority":"untrusted"})]:
            invalid.write_text(body)
            with self.assertRaisesRegex(ValueError, "unauthorized"):
                r.authorize(invalid)
        self.assertFalse(self.q.exists())

    def test_changed_reference_revokes_downstream(self):
        self.assertEqual(r.run(self.q, True)["execution"], "complete")
        altered = self.base / "fixtures"
        for step in self.task["steps"]:
            d = altered / step["id"]
            d.mkdir(parents=True)
            for f in ["verify.cjs", "results.json"]:
                shutil.copyfile(r.SOURCE / step["id"] / f, d / f)
        with (altered / "sapadal_001/results.json").open("ab") as f:
            f.write(b" ")
        with patch.object(r, "SOURCE", altered):
            self.assertEqual(r.run(self.q)["execution"], "stale")
        self.assertEqual(r.run(self.q, True)["execution"], "stale")
        self.assertEqual(self.events()[-1]["event"], "stale")

    def test_dependency_and_implementation_drift(self):
        r.run(self.q, True)
        node, env, inputs = r.snapshot(self.task)
        with patch.object(r, "snapshot", return_value=(node, dict(env, worker="changed"), inputs)):
            self.assertEqual(r.run(self.q, True)["execution"], "stale")

    def test_disk_limit_includes_uncommitted_bytes(self):
        self.q.mkdir()
        (self.q / "aborted.pending").write_bytes(b"x" * (self.cap - 8192))
        with patch.object(r.worker, "execute", side_effect=AssertionError):
            self.assertEqual(r.run(self.q, True)["execution"], "blocked")
        self.assertLessEqual(sum(p.stat().st_size for p in self.q.iterdir()), self.cap)

    def test_timeout(self):
        limits = dict(self.task["limits"], seconds_per_attempt=0.5)
        _, metrics = r.worker.execute(shutil.which("node.exe"), b"while(true){}", limits)
        self.assertEqual(metrics["failure"], "timeout")

    def test_memory_limit(self):
        # The Windows job peak counter can include a rejected allocation.
        code = b"""
        try {
          const b = Buffer.alloc(160*1024*1024, 1);
          console.log('allocated', b[b.length-1]);
        } catch (e) {
          console.log(e.name, e.message);
          process.exitCode = 42;
        }"""
        node = shutil.which("node.exe")
        limits = self.task["limits"]
        denied, low = r.worker.execute(node, code, dict(limits, job_bytes=96 * 1024**2))
        allowed, high = r.worker.execute(node, code, limits)
        self.assertEqual(low["exit_code"], 42)
        self.assertIn(b"Failed to allocate memory", denied)
        self.assertIsNone(high["failure"])
        self.assertEqual(allowed.strip(), b"allocated 1")

    def test_poison_and_budget(self):
        with patch.object(r.worker, "execute", return_value=(b"{}", dict(failure=None))) as worker:
            for state in ["failed", "dead_letter", "dead_letter"]:
                self.assertEqual(r.run(self.q, True)["execution"], state)
            self.assertEqual(worker.call_count, 2)
        self.assertEqual(self.events()[-1]["reason"], "reference mismatch")

    def test_corrupt_event_fails_closed(self):
        r.run(self.q, True)
        with next(self.q.glob("*.event")).open("ab") as f:
            f.write(b" ")
        with self.assertRaisesRegex(ValueError, "broken journal"):
            r.run(self.q)

    def test_comparison_boundary(self):
        self.assertTrue(r.compare([1.0 + 1e-11], [1.0]))
        self.assertFalse(r.compare([1.0 + 1e-9], [1.0]))
        self.assertFalse(r.compare(True, 1))
        self.assertFalse(r.compare({"a":1,"b":2}, {"b":2,"a":1}))


if __name__ == "__main__":
    unittest.main()
