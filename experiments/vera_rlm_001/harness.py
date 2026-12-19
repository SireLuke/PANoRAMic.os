"""Bounded recursive scheduler, durable checkpoint and separate exact verifier."""
from contextlib import closing, contextmanager
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sqlite3
from typing import Protocol

from .contracts import digest, encode, implementation_digest, is_digest
from .verifier import EvidenceSource, FIXTURE, verifies

FORMAT = "pan.vera-rlm-001/v3"
VERIFIER_CONTRACT_PIN = digest({
    "protocol": "pan.vera-rlm-replay/v2",
    "implementation": {name: implementation_digest(name)
                       for name in ("__main__.py", "contracts.py", "harness.py", "verifier.py")},
})
CONFIG_FIELDS = ("schema", "source", "source_pin", "worker_identity", "worker_contract_pin", "verifier_contract_pin", "limits")
MAX_STEP_SLICE = 64
MAX_RECEIPTS = 55
MAX_PROPOSAL_BYTES = 2_048
LEAF_WIDTH = 2
TERMINAL = {"passed", "failed"}
WORKER_OUTCOMES = {"worker_accepted", "worker_failed", "verifier_rejected", "invalid_proposal", "interrupted"}
TASK_OUTCOMES = {"aggregate_accepted": "passed", "child_failed": "failed",
                 "depth_limit": "failed", "budget_exhausted": "failed"}


@dataclass(frozen=True)
class Limits:
    depth: int = 2
    attempts: int = 2
    calls: int = 8

    def __post_init__(self):
        for name, value, low, high in (("depth", self.depth, 0, 3),
                                      ("attempts", self.attempts, 1, 3),
                                      ("calls", self.calls, 1, 12)):
            if type(value) is not int or not low <= value <= high:
                raise ValueError(f"{name} must be an integer in {low}..{high}")


class Worker(Protocol):
    identity: str

    @property
    def contract_pin(self) -> str: ...

    def propose(self, context: dict) -> object: ...


class EvidenceError(ValueError):
    """Missing, inconsistent, or corrupt checkpoint evidence."""


@contextmanager
def open_run(path: Path, *, create: bool = False, source: EvidenceSource = FIXTURE):
    if type(source) is not EvidenceSource:
        raise ValueError("run requires a bounded EvidenceSource")
    path = path.resolve()
    if not create and not path.is_file():
        raise ValueError("run database does not exist")
    # A separate SQLite database gives a process-owned OS lock while the main
    # database can commit the in-flight attempt before calling a worker.
    with closing(sqlite3.connect(f"{path}.lease", timeout=0)) as lease:
        try:
            lease.execute("BEGIN EXCLUSIVE")
        except sqlite3.OperationalError as exc:
            raise ValueError("run lease unavailable") from exc
        with closing(sqlite3.connect(path, timeout=0)) as database:
            if create:
                with database:
                    database.execute("CREATE TABLE IF NOT EXISTS checkpoint (id INTEGER PRIMARY KEY, body TEXT)")
                    database.execute("CREATE TABLE IF NOT EXISTS receipt (seq INTEGER PRIMARY KEY, body TEXT)")
            yield Run(database, source)


def task(span):
    return {"span": list(span), "status": "ready", "attempts": 0, "feedback": None}


class Run:
    def __init__(self, database, source):
        self.database = database
        self.source = source

    def _verifier_contract(self):
        if self.source.adapter_pin is None:
            return VERIFIER_CONTRACT_PIN
        return digest({"harness": VERIFIER_CONTRACT_PIN, "adapter": self.source.adapter_pin})

    def _verifies(self, span, result):
        return verifies(span, result, self.source.records)

    def initialize(self, limits: Limits, worker: Worker):
        if self.database.execute("SELECT id FROM checkpoint").fetchone():
            raise ValueError("run already initialized")
        worker_contract_pin = worker.contract_pin
        if not is_digest(worker_contract_pin):
            raise ValueError("worker must provide a SHA-256 contract pin")
        self.state = {
            "schema": FORMAT, "source": self.source.key, "source_pin": self.source.pin,
            "worker_identity": worker.identity, "worker_contract_pin": worker_contract_pin,
            "verifier_contract_pin": self._verifier_contract(), "limits": asdict(limits), "calls": 0,
            "in_flight": None, "receipt_count": 0, "tasks": {"r": task((0, len(self.source.records)))},
        }
        configuration = self._configuration()
        self.state["config_pin"] = digest(configuration)
        self.limits = limits
        self._commit("initialized", "r", configuration=configuration)

    def load(self):
        try:
            row = self.database.execute("SELECT body FROM checkpoint WHERE id = 1").fetchone()
            self.state = json.loads(row[0])
            self._check_pins()
            self.limits = Limits(**self.state["limits"])
            if type(self.state["calls"]) is not int or not 0 <= self.state["calls"] <= self.limits.calls:
                raise EvidenceError("invalid worker-call accounting")
            receipts = self.receipts()
            self._check_tree()
            self._check_journal_state(receipts)
            for key, entry in self.state["tasks"].items():
                if entry["status"] == "passed":
                    self._audit_result(key)
        except EvidenceError:
            raise
        except (KeyError, IndexError, TypeError, ValueError, sqlite3.DatabaseError) as exc:
            raise EvidenceError("invalid or incomplete checkpoint") from exc

    def _configuration(self):
        return {field: self.state[field] for field in CONFIG_FIELDS}

    def _check_pins(self):
        if self.state["schema"] == "pan.vera-rlm-001/v1":
            raise EvidenceError("v1 checkpoint lacks execution contract pins; initialize a fresh run")
        if self.state["schema"] == "pan.vera-rlm-001/v2":
            raise EvidenceError("v2 checkpoint predates record commitments; initialize a fresh run")
        if self.state["schema"] != FORMAT:
            raise EvidenceError("unsupported checkpoint schema")
        if (self.state["source"], self.state["source_pin"]) != (self.source.key, self.source.pin):
            raise EvidenceError("checkpoint source or source fingerprint differs")
        if self.state["verifier_contract_pin"] != self._verifier_contract():
            raise EvidenceError("verifier/harness contract differs from the saved run")
        if not is_digest(self.state["worker_contract_pin"]):
            raise EvidenceError("invalid worker behavioral contract pin")
        if self.state["config_pin"] != digest(self._configuration()):
            raise EvidenceError("saved run configuration fingerprint differs")

    def _check_tree(self):
        tasks = self.state["tasks"]
        if tasks["r"]["span"] != [0, len(self.source.records)] or len(tasks) > 2 ** (self.limits.depth + 1) - 1:
            raise EvidenceError("invalid root span or task limit")
        spent = 0
        for key, entry in tasks.items():
            if (not key.startswith("r") or any(ch not in "01" for ch in key[1:])
                    or len(key) - 1 > self.limits.depth
                    or entry["status"] not in {"ready", "waiting", *TERMINAL}
                    or type(entry["attempts"]) is not int
                    or not 0 <= entry["attempts"] <= self.limits.attempts):
                raise EvidenceError("invalid task")
            status = entry["status"]
            if status != "passed" and ("result" in entry or "accepted_call" in entry):
                raise EvidenceError(f"non-passed task carries an accepted result: {key}")
            spent += entry["attempts"]
            children = [key + bit for bit in "01"]
            lo, hi = entry["span"]
            if key != "r" and (key[:-1] not in tasks or key[:-1] + str(1 - int(key[-1])) not in tasks):
                raise EvidenceError("orphaned task")
            if entry["status"] == "waiting" or any(child in tasks for child in children):
                middle = (lo + hi) // 2
                if (hi - lo <= LEAF_WIDTH or tasks[children[0]]["span"] != [lo, middle]
                        or tasks[children[1]]["span"] != [middle, hi]):
                    raise EvidenceError("invalid child coverage")
                child_states = [tasks[child]["status"] for child in children]
                if ((status == "passed" and (child_states != ["passed", "passed"]
                                             or "accepted_call" in entry))
                        or (status == "failed" and "failed" not in child_states)
                        or status == "ready"):
                    raise EvidenceError(f"parent disposition disagrees with child tasks: {key}")
        if spent != self.state["calls"]:
            raise EvidenceError("worker-call accounting disagrees with task attempts")
        pending = self.state["in_flight"]
        if pending is not None:
            if type(pending) is not dict or set(pending) != {"task", "call"}:
                raise EvidenceError("in-flight call carries completed data or invalid fields")
            if tasks["r"]["status"] in TERMINAL:
                raise EvidenceError("terminal checkpoint contains an in-flight call")
            if (type(pending["call"]) is not int or pending["call"] != spent
                    or not spent or tasks[pending["task"]]["status"] != "ready"):
                raise EvidenceError("invalid in-flight call provenance")

    def _check_journal_state(self, receipts):
        tasks = self.state["tasks"]
        attempts = dict.fromkeys(tasks, 0)
        outcomes = {}
        active = None
        calls = 0
        for row in receipts[1:]:
            event, key = row["event"], row["task"]
            if key not in tasks or key in outcomes or "r" in outcomes:
                raise EvidenceError("receipt follows a terminal task or names an unknown task")
            if active is not None and event not in WORKER_OUTCOMES:
                raise EvidenceError("in-flight call is missing its completion receipt")
            if event in {"worker_started", "interrupted"} and (
                    {"proposal", "result", "accepted_call"} & row.keys()):
                raise EvidenceError("in-flight or interrupted receipt carries completed data")
            if event == "worker_started":
                lo, hi = tasks[key]["span"]
                if hi - lo > LEAF_WIDTH:
                    raise EvidenceError("worker call was started for a nonleaf task")
                calls += 1
                attempts[key] += 1
                if type(row["call"]) is not int or row["call"] != calls:
                    raise EvidenceError("worker starts are out of order")
                active = {"task": key, "call": calls}
            elif event in WORKER_OUTCOMES:
                if type(row["call"]) is not int or active != {"task": key, "call": row["call"]}:
                    raise EvidenceError("worker completion lacks its matching start")
                active = None
                exhausted = event != "worker_accepted" and (
                    attempts[key] >= self.limits.attempts or calls >= self.limits.calls)
                if row["exhausted"] is not exhausted:
                    raise EvidenceError("worker disposition disagrees with saved limits")
                if event == "worker_accepted":
                    if tasks[key].get("accepted_call") != row["call"]:
                        raise EvidenceError("accepted worker call disagrees with checkpoint")
                    outcomes[key] = "passed"
                elif exhausted:
                    outcomes[key] = "failed"
            elif event in TASK_OUTCOMES:
                outcomes[key] = TASK_OUTCOMES[event]
                if event == "aggregate_accepted" and row["result"] != tasks[key].get("result"):
                    raise EvidenceError("aggregate result disagrees with checkpoint")
            elif event != "delegated":
                raise EvidenceError("unknown persisted receipt event")

        if active != self.state["in_flight"]:
            raise EvidenceError("in-flight call disagrees with journal completion")
        if calls != self.state["calls"] or any(
                entry["attempts"] != attempts[key] for key, entry in tasks.items()):
            raise EvidenceError("worker attempts disagree with the journal")
        if outcomes != {key: entry["status"] for key, entry in tasks.items()
                        if entry["status"] in TERMINAL}:
            raise EvidenceError("terminal task status disagrees with the journal")

    def _started_call(self, key, call):
        return next((receipt for receipt in self.receipts()
                     if receipt["event"] == "worker_started" and receipt["task"] == key
                     and receipt["call"] == call), None)

    def _audit_result(self, key):
        tasks = self.state["tasks"]
        entry = tasks[key]
        result = entry.get("result")
        if entry["status"] != "passed" or not self._verifies(entry["span"], result):
            raise EvidenceError(f"missing or invalid accepted evidence for {key}")
        if key + "0" in tasks:
            for child in (key + "0", key + "1"):
                self._audit_result(child)
        else:
            call = entry.get("accepted_call")
            started = self._started_call(key, call)
            if (started is None or started["worker_identity"] != self.state["worker_identity"]
                    or started["context"]["records"] != self._context(key)["records"]
                    or not any(receipt["event"] == "worker_accepted" and receipt["task"] == key
                               and receipt["call"] == call and self._verifies(entry["span"], receipt["proposal"])
                               for receipt in self.receipts())):
                raise EvidenceError(f"missing or invalid worker receipt for {key}")
        return result

    def receipts(self):
        count = self.state["receipt_count"]
        if type(count) is not int or not 1 <= count <= MAX_RECEIPTS:
            raise EvidenceError("invalid receipt count")
        rows = self.database.execute("SELECT seq, body FROM receipt ORDER BY seq LIMIT ?",
                                     (MAX_RECEIPTS + 1,)).fetchall()
        if [seq for seq, _ in rows] != list(range(1, count + 1)):
            raise EvidenceError("incomplete or inconsistent receipt journal")
        receipts = [json.loads(body) for _, body in rows]
        if any(row["source"] != self.source.key or row["source_pin"] != self.source.pin for row in receipts):
            raise EvidenceError("receipt source pin differs")
        if (receipts[0]["event"] != "initialized"
                or receipts[0]["configuration"] != self._configuration()
                or any(row["config_pin"] != self.state["config_pin"] for row in receipts)):
            raise EvidenceError("receipt run configuration differs")
        return receipts

    def _commit(self, event, key, **details):
        receipt = {"event": event, "task": key, "source": self.source.key, "source_pin": self.source.pin,
                   "config_pin": self.state["config_pin"], **details}
        self.state["receipt_count"] += 1
        if self.state["receipt_count"] > MAX_RECEIPTS:
            raise EvidenceError("receipt limit exceeded")
        with self.database:
            self.database.execute("INSERT OR REPLACE INTO checkpoint VALUES (1, ?)", (encode(self.state),))
            self.database.execute("INSERT INTO receipt (body) VALUES (?)", (encode(receipt),))

    def _context(self, key):
        entry = self.state["tasks"][key]
        lo, hi = entry["span"]
        return {
            "task": key, "fixture": self.source.key, "source_pin": self.source.pin, "span": [lo, hi],
            "records": [{"id": name, "status": status} for name, status in self.source.records[lo:hi]],
            "feedback": entry["feedback"],
        }

    def summary(self):
        return {**self.state, "receipts": len(self.receipts())}

    def advance(self, worker: Worker, steps: int = MAX_STEP_SLICE):
        self._check_pins()
        if worker.contract_pin != self.state["worker_contract_pin"]:
            raise EvidenceError("worker behavioral contract differs from the saved run")
        if worker.identity != self.state["worker_identity"]:
            raise ValueError("worker identity differs from the saved run")
        if type(steps) is not int or not 1 <= steps <= MAX_STEP_SLICE:
            raise ValueError("invalid step slice")
        for _ in range(steps):
            if self.state["tasks"]["r"]["status"] in TERMINAL:
                break
            self._step(worker)
        return self.summary()

    def _step(self, worker):
        tasks = self.state["tasks"]
        pending = self.state["in_flight"]
        if pending is not None:
            self._finish_attempt(pending["task"], pending["call"], "interrupted")
            return
        for key, entry in sorted(tasks.items()):
            if entry["status"] == "ready":
                self._dispatch(key, entry, worker)
                return
            if entry["status"] == "waiting":
                children = (key + "0", key + "1")
                statuses = [tasks[child]["status"] for child in children]
                if "failed" in statuses:
                    entry["status"] = "failed"
                    self._commit("child_failed", key, children=list(children))
                    return
                if statuses == ["passed", "passed"]:
                    evidence = [item for child in children for item in self._audit_result(child)["evidence"]]
                    result = {"count": len(evidence), "evidence": evidence}
                    if not self._verifies(entry["span"], result):
                        raise EvidenceError("child evidence failed aggregate verification")
                    entry.update(status="passed", result=result)
                    self._commit("aggregate_accepted", key, children=list(children), result=result)
                    return
        raise EvidenceError("checkpoint has no actionable task")

    def _dispatch(self, key, entry, worker):
        lo, hi = entry["span"]
        if hi - lo > LEAF_WIDTH:
            if len(key) - 1 >= self.limits.depth:
                entry["status"] = "failed"
                self._commit("depth_limit", key)
                return
            middle = (lo + hi) // 2
            self.state["tasks"].update({key + "0": task((lo, middle)), key + "1": task((middle, hi))})
            entry["status"] = "waiting"
            self._commit("delegated", key, children=[key + "0", key + "1"], span=[lo, hi])
            return
        if self.state["calls"] >= self.limits.calls or entry["attempts"] >= self.limits.attempts:
            entry["status"] = "failed"
            self._commit("budget_exhausted", key)
            return
        self.state["calls"] += 1
        entry["attempts"] += 1
        call = self.state["calls"]
        self.state["in_flight"] = {"task": key, "call": call}
        context = self._context(key)
        self._commit("worker_started", key, call=call, worker_identity=worker.identity,
                     tool="select_fixture_evidence", context=context)
        try:
            proposal = worker.propose(context)
        except Exception as exc:
            # The type is sufficient for a receipt. Error text can contain local configuration.
            self._finish_attempt(key, call, "worker_failed", error_type=type(exc).__name__[:64])
            return
        try:
            serialized = encode(proposal)
            if len(serialized.encode("utf-8")) > MAX_PROPOSAL_BYTES:
                raise ValueError("oversized proposal")
            proposal = json.loads(serialized)
        except (TypeError, ValueError, RecursionError):
            self._finish_attempt(key, call, "invalid_proposal")
            return
        self._finish_attempt(key, call, "worker_accepted" if self._verifies(entry["span"], proposal)
                             else "verifier_rejected", proposal=proposal)

    def _finish_attempt(self, key, call, event, **details):
        entry = self.state["tasks"][key]
        if event == "worker_accepted":
            entry.update(status="passed", result=details["proposal"], accepted_call=call, feedback=None)
        else:
            entry["feedback"] = event
            if entry["attempts"] >= self.limits.attempts or self.state["calls"] >= self.limits.calls:
                entry["status"] = "failed"
        self.state["in_flight"] = None
        self._commit(event, key, call=call, exhausted=entry["status"] == "failed", **details)
