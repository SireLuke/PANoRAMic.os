"""Local prototype CLI. Run with python -m experiments.vera_rlm_001."""
import argparse
import json
from pathlib import Path
import sqlite3
import sys
from http.client import HTTPException

from .harness import Limits, MAX_STEP_SLICE, open_run
from .workers import FixtureWorker, OllamaWorker


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "run", "status", "receipts"))
    parser.add_argument("database", type=Path)
    parser.add_argument("--model", help="installed local Ollama tag, default is the deterministic fixture")
    parser.add_argument("--depth", type=int, help="initial depth limit, default 2")
    parser.add_argument("--attempts", type=int, help="initial attempts per leaf, default 2")
    parser.add_argument("--calls", type=int, help="initial total worker-call limit, default 8")
    parser.add_argument("--steps", type=int, default=MAX_STEP_SLICE, help="maximum steps in this run slice")
    args = parser.parse_args(argv)
    limits = {name: getattr(args, name) for name in ("depth", "attempts", "calls")
              if getattr(args, name) is not None}
    if args.action != "init" and limits:
        parser.error("depth, attempts and calls are fixed at initialization")
    try:
        with open_run(args.database, create=args.action == "init") as run:
            if args.action == "init":
                worker = OllamaWorker(args.model) if args.model else FixtureWorker()
                run.initialize(Limits(**limits), worker)
            else:
                run.load()
            if args.action == "run" and run.state["tasks"]["r"]["status"] not in {"passed", "failed"}:
                worker = OllamaWorker(args.model) if args.model else FixtureWorker()
                run.advance(worker, args.steps)
            result = run.receipts() if args.action == "receipts" else run.summary()
            print(json.dumps(result, indent=2, sort_keys=True))
            return int(args.action in {"run", "status"} and run.state["tasks"]["r"]["status"] == "failed")
    except KeyboardInterrupt:
        print("Interrupted. Any in-flight call remains charged in the checkpoint.", file=sys.stderr)
        return 130
    except (ValueError, KeyError, TypeError, OSError, sqlite3.DatabaseError, HTTPException) as exc:
        print(f"VERA-RLM-001: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
