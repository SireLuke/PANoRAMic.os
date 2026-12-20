"""Inspect, plan, propose, test and generate a review request on a private ledger."""
from contextlib import closing, contextmanager
from difflib import unified_diff
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

from .proposal import Rejected, reject_out_of_scope
from .checker import (CHECK_COMMAND, CURRENT, NAMES, TARGET, canonical, check_artifact, check_chain,
                      checker_pin, digest, inspect, micro_signature, origin, plan, proposal_matches, require)

TERMINAL = {"approval_requested", "worker_failed", "test_failed", "attempts_exhausted"}
SCHEMA = CURRENT


@contextmanager
def open_ledger(path, repo):
    path = path.resolve()
    require(path.suffix == ".sqlite" and not path.is_relative_to(repo.resolve()),
            "choose a .sqlite ledger outside the approved checkout")
    with closing(sqlite3.connect(f"{path}.lease", timeout=0)) as lease:
        lease.execute("BEGIN EXCLUSIVE")
        with closing(sqlite3.connect(path, timeout=0)) as conn:
            with conn:
                conn.execute("CREATE TABLE IF NOT EXISTS receipt (seq INTEGER PRIMARY KEY, body TEXT)")
            yield conn


def receipts(conn):
    values = conn.execute("SELECT seq, body FROM receipt ORDER BY seq LIMIT 13").fetchall()
    require([seq for seq, _ in values] == list(range(1, len(values) + 1)), "ledger sequence has gaps")
    rows = [json.loads(body) for _, body in values]
    check_chain(rows)
    return rows


def append(conn, rows, event, data):
    receipt = {"seq": len(rows) + 1, "event": event, "data": data,
               "previous": rows[-1]["hash"] if rows else "0" * 64}
    receipt["hash"] = digest(receipt)
    with conn:
        conn.execute("INSERT INTO receipt VALUES (?, ?)", (receipt["seq"], canonical(receipt)))


def compile_patch(before, proposal):
    require(proposal_matches(proposal), "proposal exceeds the authorized link edit")
    original = ", ".join(NAMES)
    require(before.count(original) == 1, "authorized sentence is ambiguous")
    links = ", ".join(f"[{name}]({proposal['links'][name]})" for name in NAMES)
    after = before.replace(original, links)
    patch = "".join(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                 fromfile=f"a/{TARGET}", tofile=f"b/{TARGET}"))
    require(len(patch.encode()) <= 4096, "compiled patch exceeds byte limit")
    return patch


def run_tests(before, patch):
    command = [sys.executable, "-I", "-B", str(Path(__file__).with_name("checker.py")), "--test"]
    completed = subprocess.run(command, input=canonical({"before": before, "patch": patch}),
                               text=True, encoding="utf-8", capture_output=True, timeout=10, check=False)
    if completed.returncode != 0:
        return {"command": CHECK_COMMAND, "exit": completed.returncode,
                "diagnostic": "allowlisted-check-failed"}
    return {"command": CHECK_COMMAND, "exit": 0, "observed": json.loads(completed.stdout)}


def export(rows):
    result = {"schema": SCHEMA, "head": check_chain(rows), "receipts": rows}
    if rows and rows[-1]["event"] == "approval_requested":
        result["micro_signature"] = micro_signature(rows)
    return result


def step(conn, rows, before, worker):
    last = rows[-1]["event"] if rows else None
    if last is None:
        append(conn, rows, "inspected", origin())
    elif last == "inspected":
        append(conn, rows, "planned", plan())
    elif last == "worker_started":
        append(conn, rows, "interrupted", {"attempt": rows[-1]["data"]["attempt"]})
    elif last in {"planned", "interrupted"}:
        starts = [row for row in rows if row["event"] == "worker_started"]
        if len(starts) >= 2:
            append(conn, rows, "attempts_exhausted", {"limit": 2})
            return
        append(conn, rows, "worker_started", {**worker.identity, "attempt": len(starts) + 1})
        rows = receipts(conn)
        try:
            proposal, stats, raw = worker.propose()
            if not proposal_matches(proposal):
                reject_out_of_scope(proposal, raw)
            patch = compile_patch(before, proposal)
        except Rejected as exc:
            append(conn, rows, "worker_failed", exc.details)
            return
        except Exception:
            append(conn, rows, "worker_failed", Rejected("worker-error").details)
            return
        append(conn, rows, "modified", {"proposal": proposal, "patch": patch, "measurements": stats, "raw": raw})
    elif last == "modified":
        test = run_tests(before, rows[-1]["data"]["patch"])
        append(conn, rows, "tested" if test["exit"] == 0 else "test_failed", test)
    elif last == "tested":
        _, outcome = check_artifact(before, rows, complete=False)
        append(conn, rows, "verified", {"checker_pin": checker_pin(), "patch_sha256": outcome["patch_sha256"]})
    elif last == "verified":
        _, outcome = check_artifact(before, rows[:-1], complete=False)
        require(rows[-1]["data"] == {"checker_pin": checker_pin(), "patch_sha256": outcome["patch_sha256"]},
                "saved verification does not match the independently tested patch")
        append(conn, rows, "approval_requested", {"state": "pending_human_review"})
    else:
        raise ValueError("unknown persisted execution stage")


def advance(repo, path, worker, steps=12):
    require(type(steps) is int and 1 <= steps <= 12, "step budget must be 1..12")
    before = inspect(repo)
    with open_ledger(path, repo) as conn:
        for _ in range(steps):
            rows = receipts(conn)
            if rows:
                require(rows[0]["event"] == "inspected" and rows[0]["data"] == origin(),
                        "saved origin differs")
            if len(rows) > 1:
                require(rows[1]["event"] == "planned" and rows[1]["data"] == plan(), "saved plan differs")
            for row in rows:
                if row["event"] == "worker_started":
                    require({key: value for key, value in row["data"].items() if key != "attempt"}
                            == worker.identity, "saved model or worker contract differs")
            if rows and rows[-1]["event"] in TERMINAL:
                break
            require(len(rows) <= 10, "ledger event budget exhausted")
            step(conn, rows, before, worker)
        rows = receipts(conn)
        if rows and rows[-1]["event"] == "approval_requested":
            check_artifact(before, rows)
        return export(rows)
