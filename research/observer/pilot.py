"""One local observer pilot and a network-free verification command."""
import argparse
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time
import uuid

import observer as o
import verification

HERE = Path(__file__).resolve().parent


def run_trial(condition, output, commitments, executable, models, revision):
    from owned_ollama import OwnedOllama, existing_idle, physical_available

    trial = o.Trial(condition, uuid.uuid4().hex)
    started = time.monotonic()
    deadline = started + o.SECONDS
    ledger = o.Ledger(output / f"{condition}.jsonl")
    server = None
    peak = None
    reason = "startup_failed"
    detail = None
    try:
        stock = existing_idle()
        free = physical_available()
        disk = shutil.disk_usage(output).free
        ledger.add("start", schema=o.SCHEMA, condition=condition, trial=trial.trial_id, model=o.MODEL,
                   digest=o.DIGEST, revision=revision, platform=platform.platform(), python=platform.python_version(),
                   stock_ollama_version=stock["version"], model_size=stock["size"], available_ram_bytes=free,
                   disk_free_bytes=disk, limits=dict(turns=o.TURNS, per_turn=o.PER_TURN, generated=o.TRIAL_TOKENS,
                                                  seconds=o.SECONDS, job_memory_bytes=12 * 1024**3))
        o.require(free >= 12 * 1024**3 and disk >= 2 * 1024**3, "insufficient resource headroom")
        server = OwnedOllama(executable, models, deadline)
        o.require(server.state["version"] == stock["version"], "owned and installed server versions differ")
        reason = "turn_limit"
        while trial.turns < o.TURNS and trial.generated < o.TRIAL_TOKENS:
            remaining = deadline - time.monotonic() - 5
            if remaining <= 0:
                reason = "time_limit"
                break
            o.require(not o.unique_json(o.request(11434, "/api/ps"))["models"], "existing server became busy")
            remaining = deadline - time.monotonic() - 5
            if remaining <= 0:
                reason = "time_limit"
                break
            plan = trial.plan()
            ledger.add("dispatch", plan=plan)
            turn_start = time.monotonic()
            raw = None
            try:
                raw = o.infer(server.port, plan["request"], min(remaining, 90))
            except (subprocess.TimeoutExpired, OSError, ValueError) as error:
                trial.turns += 1
                charge = plan["request"]["options"]["num_predict"]
                trial.generated += charge
                trial.failed = True
                detail = "inference deadline exceeded" if isinstance(error, subprocess.TimeoutExpired) else str(error)
                observed = dict(correct=None, error=detail, charged=charge)
                reason = "timeout" if isinstance(error, subprocess.TimeoutExpired) else "transport_refusal"
            else:
                observed = o.outcome(trial, plan, raw)
                if trial.failed:
                    reason, detail = "response_refusal", observed["error"]
            ledger.add("response", raw=raw, outcome=observed, elapsed_seconds=round(time.monotonic() - turn_start, 6))
            if trial.failed:
                break
        if not trial.failed and trial.generated == o.TRIAL_TOKENS:
            reason = "generated_token_limit"
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        reason, detail = "environment_refusal", str(error)
    finally:
        if server is not None:
            try:
                peak = server.job.peak()
            except OSError as error:
                reason, detail = "resource_observation_failed", str(error)
            finally:
                try:
                    server.close()
                except (OSError, subprocess.SubprocessError) as error:
                    reason, detail = "termination_failed", str(error)
        ledger.add("stop", reason=reason, detail=detail, peak_job_commit_bytes=peak,
                   elapsed_seconds=round(time.monotonic() - started, 6), summary=trial.summary())
        ledger.close()
    commitment = dict(head=ledger.head, events=ledger.index, condition=condition, trial=trial.trial_id)
    o.write_once(commitments / f"{condition}.json", commitment)
    o.require(trial.generated <= o.TRIAL_TOKENS, "trial charge overflow")
    summary = o.verify(ledger.path, commitment)
    return dict(condition=condition, commitment=commitment, summary=summary, reason=reason, detail=detail,
                peak_job_commit_bytes=peak, elapsed_seconds=round(time.monotonic() - started, 6))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("run", "verify"))
    parser.add_argument("--evidence", required=True, type=Path)
    parser.add_argument("--commitments", required=True, type=Path)
    parser.add_argument("--inventory", type=Path)
    parser.add_argument("--partial", choices=o.CONDITIONS, metavar="CONDITION")
    parser.add_argument("--ollama-exe", type=Path)
    parser.add_argument("--models", type=Path)
    args = parser.parse_args()
    if args.mode == "verify":
        try:
            o.require(args.inventory is not None, "expected inventory is required (--inventory)")
            evidence, commitments = args.evidence.resolve(), args.commitments.resolve()
            o.require(not evidence.is_relative_to(commitments) and not commitments.is_relative_to(evidence),
                      "commitments must be outside the trial directory")
            receipt = verification.verify_inventory(evidence, commitments, args.inventory, args.partial)
        except verification.EVIDENCE_ERRORS as error:
            print(o.canonical(dict(status="REJECTED", reason=str(error))).decode(), file=sys.stderr)
            return 1
        print(o.canonical(receipt).decode())
        return 3 if args.partial else 0
    o.require(args.inventory is None and args.partial is None, "verification options require verify mode")
    evidence, commitments = args.evidence.resolve(), args.commitments.resolve()
    o.require(not evidence.is_relative_to(commitments) and not commitments.is_relative_to(evidence),
              "commitments need separate custody outside the trial directory")
    o.require(os.name == "nt" and args.ollama_exe and args.models, "Windows and the existing Ollama paths are required")
    for path in (evidence, commitments, args.models.resolve()):
        o.require(path.drive.upper() != "B:", "the recovery drive is outside the experiment")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=HERE, timeout=5, text=True).strip()
    clean = subprocess.check_output(["git", "status", "--porcelain", "--", "."], cwd=HERE, timeout=5, text=True)
    o.require(not clean, "commit and pin the clean harness before running")
    subprocess.run([sys.executable, "-B", "-m", "unittest", "-q", "test_observer"], cwd=HERE, timeout=30, check=True)
    evidence.mkdir()
    commitments.mkdir()
    total = 0
    for condition in o.CONDITIONS:
        o.require(total + o.TRIAL_TOKENS <= o.PILOT_TOKENS, "pilot budget exhausted")
        report = run_trial(condition, evidence, commitments, args.ollama_exe, args.models, revision)
        o.write_once(evidence / f"{condition}-summary.json", report)
        total += report["summary"]["generated_tokens"]
        print(o.canonical(report).decode(), flush=True)
        if report["reason"] not in ("turn_limit", "generated_token_limit", "time_limit"):
            raise SystemExit("Pilot halted on first refusal")


if __name__ == "__main__":
    raise SystemExit(main())
