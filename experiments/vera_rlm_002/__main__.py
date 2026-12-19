"""Run the approved Commons link task against an explicitly selected checkout."""
import argparse
from http.client import HTTPException
import json
from pathlib import Path
import sqlite3
import sys

from .runner import TERMINAL, advance
from .worker import MODELS, LocalWorker


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--model", choices=MODELS, required=True)
    parser.add_argument("--steps", type=int, default=12)
    args = parser.parse_args()
    try:
        artifact = advance(args.repo, args.ledger, LocalWorker(args.model), args.steps)
    except KeyboardInterrupt:
        return 130
    except (ValueError, KeyError, OSError, HTTPException, sqlite3.Error) as exc:
        print(f"VERA-RLM-002: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(artifact, indent=2, sort_keys=True))
    last = artifact["receipts"][-1]["event"]
    return int(last in TERMINAL and last != "approval_requested")


if __name__ == "__main__":
    sys.exit(main())
