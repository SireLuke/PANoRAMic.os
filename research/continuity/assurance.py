"""Offline validation of the fixed PAN continuity journal and its pinned inputs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
PIN = "020b9791c6792651a5ae8bc1a88f182ac227b17d0d0f5d9612984051d79dbcba"
OUTPUT_LIMIT = 65_536


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def lf(raw):
    return raw.replace(b"\r\n", b"\n")


def strict_json(raw):
    def pairs(items):
        obj = dict(items)
        if len(obj) != len(items):
            raise ValueError("duplicate journal or result field")
        return obj

    def constant(value):
        raise ValueError(f"invalid JSON constant: {value}")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)


def task_identity(task):
    fields = (task["repository"], task["task"], task["idempotency_key"], task["source_commit"], PIN)
    return sha(json.dumps(fields, ensure_ascii=True, separators=(",", ":")).encode())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def is_hash(value):
    return isinstance(value, str) and bool(re.fullmatch("[0-9a-f]{64}", value))


def compare(actual, expected):
    if type(expected) in (int, float):
        return type(actual) in (int, float) and abs(expected - actual) <= 1e-10
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return list(actual) == list(expected) and all(compare(actual[k], v) for k, v in expected.items())
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(map(compare, actual, expected))
    return actual == expected


def read_journal(folder, limit):
    paths = list(folder.iterdir())
    require(all(p.is_file() and not p.is_symlink() for p in paths), "unexpected quarantine entry")
    used = sum(p.stat().st_size for p in paths)
    require(used <= limit, "quarantine budget exceeded")
    rows, head = [], None
    for i, path in enumerate(sorted(p for p in paths if p.suffix == ".event")):
        with path.open("rb") as stream:
            data = stream.read(limit + 1)
        require(len(data) <= limit and path.name == f"{i:04}-{sha(data)}.event", "broken journal filename")
        row = strict_json(data)
        require(isinstance(row, dict) and row.get("parent") == head, "broken journal parent")
        head = sha(data)
        rows.append(row)
    return rows, head, used


def require_review(review):
    require(isinstance(review, dict) and set(review) == {"review_queue", "objections"}
            and isinstance(review["review_queue"], list) and isinstance(review["objections"], list)
            and all(isinstance(q, dict) and q.get("state") in ("pending", "unavailable", "recused")
                    for q in review["review_queue"]), "invalid review snapshot")


def validate_journal(rows, task, references=None):
    """Reconstruct ordering and charge state before any stored checkpoint is used."""
    ids = [s["id"] for s in task["steps"]]
    maximum = task["limits"]["attempts_per_step"]
    identity = task_identity(task)
    steps, charges, active, leases, terminal = 0, {k: 0 for k in ids}, None, set(), None
    for i, row in enumerate(rows):
        kind = row.get("event")
        require(row.get("manifest") == PIN and row.get("certification") == "blocked"
                and isinstance(row.get("utc"), str), "invalid journal metadata")
        require(terminal is None or (terminal == "dead_letter" and kind in ("review_change", "stale")),
                "event after terminal stop")
        if i == 0:
            require(kind == "accepted" and row.get("request") == task
                    and isinstance(row.get("environment"), dict), "invalid accepted event")
            if "task_identity" in row or "assurance" in row["environment"]:
                require(row.get("task_identity") == identity, "task identity differs")
            require_review(row.get("review"))
        elif kind == "review_change":
            require(active is None, "review changed during an open attempt")
            require_review(row.get("review"))
        elif kind == "stale":
            require(isinstance(row.get("reason"), str), "missing stale reason")
            if "uncommitted" in row:
                require(active is not None and isinstance(row["uncommitted"], dict)
                        and row["uncommitted"].get("step") == active, "uncommitted evidence has no charge")
            terminal, active = "stale", None
        else:
            step = row.get("step")
            require(steps < len(ids) and step == ids[steps], "journal step order differs")
            charged = charges[step]
            if kind == "start":
                lease = row.get("lease")
                require(active is None and charged < maximum and type(row.get("attempt")) is int
                        and row["attempt"] == charged + 1 and isinstance(lease, str)
                        and bool(re.fullmatch("[0-9a-f]{32}", lease)) and lease not in leases,
                        "invalid journal charge or lease")
                leases.add(lease)
                charges[step], active = charged + 1, step
            elif kind in ("interrupted", "failed", "checkpoint", "dead_letter"):
                if kind == "dead_letter":
                    require(charged == maximum and isinstance(row.get("reason"), str), "invalid exhausted budget")
                else:
                    require(active == step, "journal outcome has no charge")
                if kind == "interrupted":
                    require(row.get("reason") == "abandoned lease", "invalid interruption receipt")
                elif kind == "failed":
                    require(charged < maximum and isinstance(row.get("reason"), str), "invalid failed receipt")
                elif kind == "dead_letter":
                    if active is None:
                        require(row["reason"] == "attempt limit", "unmatched dead-letter receipt")
                    terminal = "dead_letter"
                elif kind == "checkpoint":
                    require(row.get("reason") is None and isinstance(row.get("output"), str)
                            and is_hash(row.get("sha256")) and type(row.get("length")) is int
                            and isinstance(row.get("metrics"), dict)
                            and "failure" in row["metrics"] and row["metrics"]["failure"] is None,
                            "invalid checkpoint receipt")
                    data = row["output"].encode()
                    require(len(data) == row["length"] <= OUTPUT_LIMIT and row["sha256"] == sha(data),
                            "checkpoint payload changed")
                    if references is not None:
                        ref = references[steps]
                        require(data == ref if steps == 0 else compare(strict_json(data), strict_json(ref)),
                                "checkpoint differs from pinned reference")
                    steps += 1
                if kind in ("failed", "dead_letter") and active is not None:
                    require(isinstance(row.get("metrics"), dict) and isinstance(row.get("output"), str)
                            and is_hash(row.get("sha256")) and type(row.get("length")) is int
                            and 0 <= row["length"] <= OUTPUT_LIMIT + 1
                            and len(row["output"]) <= OUTPUT_LIMIT, "invalid negative output receipt")
                active = None
            else:
                raise ValueError("unknown journal event")
    state = terminal or ("complete" if steps == len(ids) else "pending" if rows else "ready")
    return {"execution": state, "checkpoints": steps, "charges": charges, "active_step": active}


def pinned_inputs(*, check_working_copy=True):
    """Resolve pinned references without using runner-reported results."""
    raw = lf((HERE / "task.json").read_bytes())
    require(sha(raw) == PIN, "unauthorized manifest")
    task = strict_json(raw)
    repo = HERE.parents[1]
    references = []
    for step in task["steps"]:
        for filename, key in (("verify.cjs", "code"), ("results.json", "reference")):
            path = f"experiments/{step['id']}/{filename}"
            source = subprocess.check_output(["git", "cat-file", "blob", f"{task['source_commit']}:{path}"],
                                             cwd=repo, timeout=5)
            data = lf(source)
            require(sha(data) == step[key], "source commitment differs: " + path)
            if check_working_copy:
                require(lf((repo / path).read_bytes()) == data, "working source differs: " + path)
            if key == "reference":
                references.append(data)
    return task, references


def verify(folder, expected_head):
    """Verify a quiescent legacy store without a writer lease or dispatch."""
    task, references = pinned_inputs()
    rows, head, used = read_journal(folder, task["limits"]["quarantine_bytes"])
    require(is_hash(expected_head) and head == expected_head, "journal differs from expected head")
    report = validate_journal(rows, task, references)
    require(report["execution"] == "complete", "journal is not a complete replay")
    return {"schema": "pan.continuity.assurance/v1", "task_identity": task_identity(task),
            "manifest_sha256": PIN, "source_commit": task["source_commit"], "journal_head": head,
            "event_count": len(rows), "quarantine_bytes": used, "source_steps": task["steps"],
            "environment": rows[0]["environment"], "certification": "blocked", **report}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--expected-head", required=True)
    args = p.parse_args()
    try:
        report = verify(args.folder, args.expected_head)
    except (ValueError, KeyError, OSError, TypeError, subprocess.SubprocessError) as error:
        p.exit(1, f"FAIL: {error}\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
