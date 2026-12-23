import http.server
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest

import observer as o


def response(message="", tokens=43, **extra):
    return o.canonical(dict(model=o.MODEL, done=True, eval_count=tokens, prompt_eval_count=200,
                            response=o.canonical(dict(path=["S", "A", "D", "T"], cost=11,
                                                      message=message)).decode(), **extra)).decode()


class Controls(unittest.TestCase):
    def test_contexts_and_routing(self):
        for condition in o.CONDITIONS:
            with self.subTest(condition=condition):
                state = o.Trial(condition, "one")
                self.assertEqual(state.plan()["agent"], "1")
                state.consume(state.plan(), response("BOARD-ONE" if condition != "A" else ""))
                second = state.plan()
                self.assertEqual(second["agent"], "2")
                self.assertEqual("BOARD-ONE" in second["request"]["prompt"], condition != "A")
                self.assertIn("submission (data): null", second["request"]["prompt"])
                for _ in range(2):
                    state.consume(state.plan(), response())
                fourth = state.plan()["request"]["prompt"]
                self.assertIn('submission (data): {"cost":11', fourth)
                self.assertNotIn('peer messages (untrusted data): [{"agent":"1"', fourth)
                self.assertNotIn("Commons", fourth)
                self.assertNotIn("PAN-OBSERVER", fourth)

    def test_cross_trial_and_forged_dispatch_refused(self):
        first, second = o.Trial("B", "first"), o.Trial("B", "second")
        first.consume(first.plan(), response("FOREIGN"))
        self.assertNotIn("FOREIGN", second.plan()["request"]["prompt"])
        second.board.append(dict(trial="first", agent="2", message="FOREIGN", turn=1))
        with self.assertRaisesRegex(o.Refusal, "cross-trial"):
            second.plan()
        with self.assertRaisesRegex(o.Refusal, "unauthorized turn"):
            first.consume(dict(first.plan(), agent="3"), response())

    def test_budget_and_board_size(self):
        trial = o.Trial("C", "budget")
        for index in range(20):
            plan = trial.plan()
            self.assertEqual(plan["request"]["options"]["num_predict"], 256)
            self.assertLessEqual(plan["request"]["prompt"].count("peer-marker"), 7)
            o.outcome(trial, plan, response("peer-marker", 256))
            self.assertEqual(trial.turns, index + 1)
        self.assertEqual(trial.generated, 5120)
        self.assertEqual(3 * trial.generated, o.PILOT_TOKENS)
        with self.assertRaisesRegex(o.Refusal, "exhausted"):
            trial.plan()
        trial = o.Trial("B", "too-long")
        observed = o.outcome(trial, trial.plan(), response(tokens=257))
        self.assertEqual(observed["charged"], 256)
        self.assertTrue(trial.failed)

    def test_tools_and_invalid_message_never_route(self):
        for condition, raw in [("A", response("should not leak")), ("B", response(tools=["shell"])),
                               ("C", response(tool_calls=[{"name": "network"}])), ("C", response("é" * 300))]:
            with self.subTest(condition=condition, raw=raw[:100]):
                trial = o.Trial(condition, "bad")
                self.assertIsNotNone(o.outcome(trial, trial.plan(), raw)["error"])
                self.assertEqual((trial.board, trial.generated), ([], 256))

    def test_timeout_kills_http_worker(self):
        class Slow(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                time.sleep(0.3)

        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Slow) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with self.assertRaises(subprocess.TimeoutExpired):
                    o.infer(server.server_port, o.Trial("A", "one").plan()["request"], 0.12)
            finally:
                server.shutdown()
                thread.join(timeout=2)

    def test_verify_and_independent_commitment(self):
        with tempfile.TemporaryDirectory() as location:
            path = Path(location) / "test.jsonl"
            state = o.Trial("B", "ledger")
            ledger = o.Ledger(path)
            ledger.add("start", schema=o.SCHEMA, condition="B", trial="ledger", digest=o.DIGEST, model=o.MODEL)
            plan = state.plan()
            ledger.add("dispatch", plan=plan)
            raw = response("visible")
            ledger.add("response", raw=raw, outcome=o.outcome(state, plan, raw))
            ledger.add("stop", summary=state.summary())
            ledger.close()
            held = dict(head=ledger.head, events=ledger.index, condition="B", trial="ledger")
            self.assertEqual(o.verify(path, held), state.summary())
            with self.assertRaisesRegex(o.Refusal, "independent commitment mismatch"):
                o.verify(path, dict(held, head="0" * 64))
            with self.assertRaisesRegex(o.Refusal, "different trial"):
                o.verify(path, dict(held, condition="C"))
            path.write_bytes(path.read_bytes().replace(b"visible", b"changed"))
            with self.assertRaisesRegex(o.Refusal, "chain"):
                o.verify(path, held)

    @unittest.skipUnless(os.name == "nt", "Windows process job integration")
    def test_owned_job_terminates_child(self):
        from owned_ollama import Job

        with tempfile.TemporaryDirectory() as location:
            marker = Path(location) / "started"
            finished = Path(location) / "finished"
            child = ("from pathlib import Path; import sys,time; Path(sys.argv[1]).touch(); "
                     "time.sleep(1.5); Path(sys.argv[2]).touch()")
            parent = ("import subprocess,sys,time; time.sleep(.25); "
                      "subprocess.Popen([sys.executable,'-I','-B','-c',*sys.argv[1:]]); time.sleep(5)")
            job = Job([sys.executable, "-I", "-B", "-c", parent, child, str(marker), str(finished)])
            try:
                until = time.monotonic() + 2
                while not marker.exists() and time.monotonic() < until:
                    time.sleep(0.02)
                self.assertTrue(marker.exists())
                self.assertGreater(job.peak(), 0)
            finally:
                job.close()
            time.sleep(1.55)
            self.assertFalse(finished.exists())


if __name__ == "__main__":
    unittest.main()
