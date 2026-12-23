"""Fail-closed offline verification of a declared observer pilot inventory."""
from datetime import datetime, timezone
import math
import re

import observer as o

SCHEMA = "pan.observer.inventory/v1"
LIMITS = dict(turns=o.TURNS, per_turn=o.PER_TURN, generated=o.TRIAL_TOKENS,
              seconds=o.SECONDS, job_memory_bytes=12 * 1024**3)
BASE_FIELDS = {"index", "parent", "timestamp", "event"}
FIELDS = {
    "start": {"schema", "condition", "trial", "model", "digest", "revision", "platform", "python",
              "stock_ollama_version", "model_size", "available_ram_bytes", "disk_free_bytes", "limits"},
    "dispatch": {"plan"},
    "response": {"raw", "outcome", "elapsed_seconds"},
    "stop": {"reason", "detail", "peak_job_commit_bytes", "elapsed_seconds", "summary"},
}
SUMMARY_FIELDS = {"condition", "commitment", "summary", "reason", "detail", "peak_job_commit_bytes", "elapsed_seconds"}
EVIDENCE_ERRORS = (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError)


def fields(value, expected, label):
    o.require(isinstance(value, dict), f"{label}: expected an object")
    missing, extra = expected - value.keys(), value.keys() - expected
    o.require(not missing, f"{label}: missing fields {', '.join(sorted(missing))}")
    o.require(not extra, f"{label}: unexpected fields {', '.join(sorted(extra))}")


def hex_id(value, width):
    return isinstance(value, str) and re.fullmatch(f"[0-9a-f]{{{width}}}", value) is not None


def read_document(path, label):
    try:
        with path.open("rb") as stream:
            data = stream.read(8193)
        o.require(len(data) <= 8192, "document exceeds 8192 bytes")
        return o.unique_json(data.decode("utf-8", errors="strict"))
    except FileNotFoundError as error:
        raise o.Refusal(f"missing {label}: {path.name}") from error
    except EVIDENCE_ERRORS as error:
        raise o.Refusal(f"invalid {label} {path.name}: {error}") from error


def inventory(path):
    value = read_document(path, "expected inventory")
    fields(value, {"schema", "revision", "trials"}, "expected inventory")
    o.require(value["schema"] == SCHEMA and hex_id(value["revision"], 40), "invalid inventory schema or revision")
    trials = value["trials"]
    fields(trials, set(o.CONDITIONS), "expected trials")
    o.require(all(hex_id(trial, 32) for trial in trials.values()), "invalid expected trial identifier")
    o.require(len(set(trials.values())) == len(trials), "duplicate expected trial identifier")
    return value


def finite_seconds(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def validate_records(rows, revision):
    o.require(len(rows) >= 2 and rows[0].get("event") == "start" and rows[-1].get("event") == "stop",
              "incomplete journal: start or stop is missing")
    prior = None
    for i, row in enumerate(rows):
        label = f"record {i}"
        event = row.get("event")
        o.require(isinstance(event, str) and event in FIELDS, f"{label}: unknown event")
        fields(row, BASE_FIELDS | FIELDS[event], label)
        stamp = row["timestamp"]
        o.require(isinstance(stamp, str), f"{label}: invalid timestamp")
        try:
            timestamp = datetime.fromisoformat(stamp)
        except ValueError as error:
            raise o.Refusal(f"{label}: invalid timestamp") from error
        o.require(timestamp.tzinfo == timezone.utc and (prior is None or timestamp >= prior),
                  f"{label}: timestamps must be ordered UTC")
        prior = timestamp
        if event in ("response", "stop"):
            o.require(finite_seconds(row["elapsed_seconds"]), f"{label}: invalid elapsed seconds")
        if event == "response":
            raw = row["raw"]
            o.require(raw is None or isinstance(raw, str) and len(raw.encode("utf-8")) <= o.BODY_LIMIT,
                      f"{label}: invalid raw response")
            fields(row["outcome"], {"correct", "error", "charged"}, f"{label} outcome")
    start = rows[0]
    o.require(start["revision"] == revision and o.canonical(start["limits"]) == o.canonical(LIMITS),
              "journal revision or limits differ from expected pilot")
    for name in ("platform", "python", "stock_ollama_version"):
        o.require(isinstance(start[name], str) and bool(start[name]), f"invalid start {name}")
    for name in ("model_size", "available_ram_bytes", "disk_free_bytes"):
        o.require(type(start[name]) is int and start[name] > 0, f"invalid start {name}")


def verify_trial(evidence, commitments, expected, condition):
    held = read_document(commitments / f"{condition}.json", "commitment")
    fields(held, {"condition", "trial", "events", "head"}, "commitment")
    o.require(held["condition"] == condition and held["trial"] == expected["trials"][condition],
              "commitment condition or trial differs from expected inventory")
    o.require(type(held["events"]) is int and 2 <= held["events"] <= 2 * o.TURNS + 2
              and hex_id(held["head"], 64), "invalid commitment head or event count")
    journal = evidence / f"{condition}.jsonl"
    try:
        rows = o.check_events(journal, held)
    except FileNotFoundError as error:
        raise o.Refusal(f"missing journal: {journal.name}") from error
    validate_records(rows, expected["revision"])
    result = o.verify_records(rows, held)
    stop = rows[-1]
    o.require(stop["detail"] is None and all(row["outcome"]["error"] is None for row in rows
                                              if row["event"] == "response"), "trial terminated with refusal")
    o.require(type(stop["peak_job_commit_bytes"]) is int and stop["peak_job_commit_bytes"] > 0,
              "missing job resource observation")
    reason = stop["reason"]
    o.require(reason == "turn_limit" and result["turns"] == o.TURNS
              or reason == "generated_token_limit" and result["generated_tokens"] == o.TRIAL_TOKENS
              or reason == "time_limit" and stop["elapsed_seconds"] >= o.SECONDS - 5,
              "incomplete trial or inconsistent stop reason")
    summary = read_document(evidence / f"{condition}-summary.json", "summary")
    fields(summary, SUMMARY_FIELDS, "summary")
    seconds = summary["elapsed_seconds"]
    # The sidecar samples elapsed time after the journal is flushed and replayed.
    o.require(finite_seconds(seconds) and 0 <= seconds - stop["elapsed_seconds"] <= 5,
              "summary runtime differs from journal")
    claimed = dict(condition=condition, commitment=held, summary=result, reason=reason, detail=stop["detail"],
                   peak_job_commit_bytes=stop["peak_job_commit_bytes"])
    o.require(o.canonical({k: v for k, v in summary.items() if k != "elapsed_seconds"}) == o.canonical(claimed),
              "summary differs from journal")
    return dict(condition=condition, trial=held["trial"], head=held["head"], events=held["events"], summary=result)


def verify_inventory(evidence, commitments, inventory_path, only=None):
    expected = inventory(inventory_path)
    conditions = (only,) if only is not None else tuple(o.CONDITIONS)
    verified = []
    for condition in conditions:
        try:
            verified.append(verify_trial(evidence, commitments, expected, condition))
        except EVIDENCE_ERRORS as error:
            raise o.Refusal(f"condition {condition}: {error}") from error
    o.require(sum(trial["summary"]["generated_tokens"] for trial in verified) <= o.PILOT_TOKENS,
              "pilot token ceiling exceeded")
    return dict(status="VERIFIED_PARTIAL" if only else "PASS", scope="partial" if only else "complete",
                revision=expected["revision"], trials=verified)
