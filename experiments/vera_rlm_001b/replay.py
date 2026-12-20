"""Run the archived stale-review case through an actual process exit and two reopens."""
import argparse
import json
import os
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

from experiments.vera_rlm_001.contracts import digest
from experiments.vera_rlm_001.harness import Limits, open_run

from .receipt import STALE_ID, load_source

MODULE = "experiments.vera_rlm_001b.replay"
CRASH_CODE = 17
ARTIFACT_SCHEMA = "pan.vera/withdrawal-replay/v2"


class StaleReviewWorker:
    identity = "vera-rlm-001b/stale-review-control/v1"
    contract_pin = digest({"worker": identity, "implementation":
                           sha256(Path(__file__).read_text(encoding="utf-8").encode()).hexdigest()})

    def propose(self, context):
        if context["feedback"] == "verifier_rejected":
            os._exit(CRASH_CODE)
        return {"count": 1, "evidence": [STALE_ID]}


def chain_head(receipts):
    head = "0" * 64
    for receipt in receipts:
        head = digest([head, receipt])
    return head


def reopen(database, source):
    with open_run(database, source=source) as run:
        run.load()
        return run.summary(), run.receipts()


def process(database):
    return subprocess.run([sys.executable, "-B", "-m", MODULE, "--advance", str(database)],
                          capture_output=True, timeout=15, check=False)


def run_replay(database):
    source = load_source()
    with open_run(database, create=True, source=source) as run:
        run.initialize(Limits(attempts=3, calls=3), StaleReviewWorker())
    interrupted = process(database)
    if interrupted.returncode != CRASH_CODE:
        raise ValueError(f"expected abrupt exit {CRASH_CODE}, got {interrupted.returncode}")
    checkpoint, prefix = reopen(database, source)

    resumed = process(database)
    if resumed.returncode != 0:
        raise ValueError(f"resume failed with exit {resumed.returncode}")
    final, receipts = reopen(database, source)

    repeated = process(database)
    if repeated.returncode != 0 or reopen(database, source) != (final, receipts):
        raise ValueError("terminal replay changed the disposition or journal")
    return {
        "schema": ARTIFACT_SCHEMA,
        "interruption": {
            "exit_code": interrupted.returncode, "calls": checkpoint["calls"],
            "in_flight": checkpoint["in_flight"], "root_status": checkpoint["tasks"]["r"]["status"],
            "receipt_count": len(prefix), "head": chain_head(prefix),
        },
        "resume_exit_code": resumed.returncode,
        "terminal_replay_exit_code": repeated.returncode,
        "final": final,
        "receipts": receipts,
        "head": chain_head(receipts),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--advance", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.advance:
        with open_run(args.database, source=load_source()) as run:
            run.load()
            run.advance(StaleReviewWorker())
    else:
        print(json.dumps(run_replay(args.database), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
