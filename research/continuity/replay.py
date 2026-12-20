"""Single-machine SAPADAL replay. No arbitrary tasks, commands or certification."""
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import sys
import uuid

import worker

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "experiments"
PIN = "020b9791c6792651a5ae8bc1a88f182ac227b17d0d0f5d9612984051d79dbcba"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lf(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


def authorize(path):
    raw = lf(path)
    if sha(raw) != PIN:
        raise ValueError("unauthorized manifest")
    return json.loads(raw)


def snapshot(task):
    node = shutil.which("node.exe")
    if not node:
        raise OSError("missing Node")
    with open(node, "rb") as f:
        node_hash = hashlib.file_digest(f, "sha256").hexdigest()
    environment = dict(node_sha256=node_hash, python=sys.version, platform=platform.platform(),
                       runner=sha(lf(Path(__file__))), worker=sha(lf(HERE / "worker.py")))
    inputs = []
    for step in task["steps"]:
        folder = SOURCE / step["id"]
        code, reference = lf(folder / "verify.cjs"), lf(folder / "results.json")
        if (sha(code), sha(reference)) != (step["code"], step["reference"]):
            raise ValueError("stale upstream " + step["id"])
        inputs.append((code, reference))
    return node, environment, inputs


def compare(actual, expected):
    # SAPADAL 002/003 compare ordered object keys and numerical values at 1e-10.
    if type(expected) in (float, int):
        return type(actual) in (float, int) and abs(expected - actual) <= 1e-10
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return list(actual) == list(expected) and all(compare(actual[k], v) for k, v in expected.items())
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(map(compare, actual, expected))
    return actual == expected


@contextmanager
def writer(folder):
    import msvcrt
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "writer.lock").open("a+b") as lock:
        lock.seek(0)
        # OS byte-range lease. Only process exit or closing this handle releases it.
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        yield


class Journal:
    """One immutable file per committed event, including the quarantined payload."""
    def __init__(self, folder, limit):
        self.folder, self.limit = folder, limit
        self.events = []
        self.head = None
        self.used = sum(p.stat().st_size for p in folder.iterdir())
        if self.used > limit:
            raise ValueError("quarantine budget exceeded")
        for i, path in enumerate(sorted(folder.glob("*.event"))):
            data = path.read_bytes()
            row = json.loads(data)
            if path.name != f"{i:04}-{sha(data)}.event" or row["parent"] != self.head:
                raise ValueError("broken journal")
            self.events.append(row)
            self.head = sha(data)

    def append(self, kind, **details):
        row = dict(event=kind, utc=datetime.now(timezone.utc).isoformat(),
                   parent=self.head, manifest=PIN, certification="blocked", **details)
        data = json.dumps(row, sort_keys=True, allow_nan=False).encode()
        if self.used + len(data) > self.limit:
            raise OSError("disk budget exhausted")
        temp = self.folder / (uuid.uuid4().hex + ".pending")
        with temp.open("xb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        temp.rename(self.folder / f"{len(self.events):04}-{sha(data)}.event")
        self.used += len(data)
        self.events.append(row)
        self.head = sha(data)


def run(folder, dispatch=False):
    task = authorize(HERE / "task.json")
    limits = task["limits"]
    with writer(folder):
        log = Journal(folder, limits["quarantine_bytes"])
        rows = log.events
        ledger = json.loads((HERE / "obstructions.json").read_bytes())
        review = {k: ledger[k] for k in ("review_queue", "objections")}
        if any(x["state"] not in ("pending", "unavailable", "recused") for x in review["review_queue"]):
            raise ValueError("unknown review state")

        def report(state, reason=None):
            return dict(execution=state, certification="blocked", reason=reason, head=log.head,
                        checkpoints=sum(r["event"] == "checkpoint" for r in rows), **review)

        if rows and rows[-1]["event"] == "stale":
            return report("stale", rows[-1]["reason"])
        def validate():
            authorize(HERE / "task.json")
            node, environment, inputs = snapshot(task)
            if rows and (rows[0]["environment"] != environment or rows[0]["request"] != task):
                raise ValueError("implementation, environment or request changed")
            return node, environment, inputs

        try:
            node, environment, inputs = validate()
        except (ValueError, OSError) as error:
            if rows:
                log.append("stale", reason=str(error))
            return report("stale" if rows else "blocked", str(error))
        if not rows:
            if not dispatch:
                return report("ready")
            log.append("accepted", request=task, environment=environment, review=review)
        # An unmatched start under a newly acquired kernel lock has lost its owner.
        if rows[-1]["event"] == "start":
            log.append("interrupted", step=rows[-1]["step"], reason="abandoned lease")
        previous = next(r["review"] for r in reversed(rows) if "review" in r)
        if previous != review:
            log.append("review_change", review=review)
        if any(r["event"] == "dead_letter" for r in rows):
            return report("dead_letter")
        for i, (code, reference) in enumerate(inputs):
            step = task["steps"][i]["id"]
            history = [r for r in rows if r.get("step") == step]
            if any(r["event"] == "checkpoint" for r in history):
                continue
            attempts = sum(r["event"] == "start" for r in history)
            if attempts >= limits["attempts_per_step"]:
                log.append("dead_letter", step=step, reason="attempt limit")
                return report("dead_letter")
            if not dispatch:
                return report("pending")
            if i >= limits["steps"] or log.used + 524288 > log.limit:
                return report("blocked", "step or disk budget")
            log.append("start", step=step, attempt=attempts + 1, lease=uuid.uuid4().hex)
            try:
                raw, metrics = worker.execute(node, code, limits)
            except OSError as error:
                raw, metrics = b"", dict(failure=str(error))
            failure = metrics["failure"]
            if not failure:
                try:
                    match = raw == reference if i == 0 else compare(json.loads(raw), json.loads(reference))
                    if not match:
                        failure = "reference mismatch"
                except ValueError:
                    failure = "invalid result"
            if len(raw) > 65536:
                failure = "output limit"
            receipt = dict(step=step, metrics=metrics, reason=failure, length=len(raw),
                           sha256=sha(raw), output=raw[:65536].decode(errors="replace"))
            try:
                validate()
            except (ValueError, OSError) as error:
                log.append("stale", reason=str(error), uncommitted=receipt)
                return report("stale", str(error))
            if failure:
                kind = "dead_letter" if attempts + 1 == limits["attempts_per_step"] else "failed"
                log.append(kind, **receipt)
                return report(kind, failure)
            log.append("checkpoint", **receipt)
        return report("complete")


if __name__ == "__main__":
    if sys.argv[1:] not in (["run"], ["status"]):
        sys.exit("Use run or status")
    try:
        result = run(HERE / "quarantine", sys.argv[1] == "run")
    except (OSError, ValueError, KeyError) as error:
        result = dict(execution="blocked", certification="blocked", reason=str(error))
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["execution"] == "complete" else 1)
