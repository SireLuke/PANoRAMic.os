"""Canonical v2 receipts and a separately located local continuity anchor."""
from contextlib import closing
from datetime import datetime, timedelta, timezone
import json
import math
import os
import re
import sqlite3
from itertools import islice

from assurance import is_hash, require, sha, strict_json, validate_journal

SCHEMA = "pan.continuity.event/v2"
HASH_FIELDS = {"node_sha256", "runner", "worker", "assurance", "protocol"}
EVENT_FIELDS = {
    "accepted": {"request", "environment", "review", "task_identity"},
    "review_change": {"review"},
    "start": {"step", "attempt", "lease"},
    "interrupted": {"step", "reason"},
    "checkpoint": {"step", "metrics", "reason", "length", "sha256", "output"},
    "failed": {"step", "metrics", "reason", "length", "sha256", "output"},
    "dead_letter": {"step", "reason"},
}
EVENT = re.compile(r"[0-9]{4}-[0-9a-f]{64}\.event")
PENDING = re.compile(r"[0-9]{4}-[0-9a-f]{64}\.pending")
MAX_FILES = 64


def canonical(row):
    return json.dumps(row, ensure_ascii=True, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def decode(data):
    row = strict_json(data.decode("utf-8", errors="strict"))
    require(isinstance(row, dict) and canonical(row) == data, "noncanonical v2 record")
    return row


def validate_expected(expected):
    require(set(expected) == {"run", "environment"} and is_hash(expected["run"]),
            "invalid independent expectations")
    env = expected["environment"]
    require(isinstance(env, dict) and set(env) == HASH_FIELDS | {"python", "platform"}
            and all(is_hash(env[key]) for key in HASH_FIELDS)
            and all(isinstance(env[key], str) and 0 < len(env[key]) <= 300
                    and env[key].isprintable() for key in ("python", "platform")),
            "invalid environment commitments")


def outcome_metrics(row, limits):
    metrics = row.get("metrics")
    require(isinstance(metrics, dict), "missing execution metrics")
    if set(metrics) == {"failure"}:
        require(row["event"] != "checkpoint" and isinstance(metrics["failure"], str)
                and metrics["failure"] and row.get("length") == 0,
                "invalid dispatch error")
        return
    require(set(metrics) == {"seconds", "peak_job_bytes", "exit_code", "failure"},
            "invalid execution metrics fields")
    seconds, peak, exit_code, failure = (metrics[key] for key in
                                         ("seconds", "peak_job_bytes", "exit_code", "failure"))
    require(type(seconds) in (int, float) and math.isfinite(seconds) and seconds >= 0
            and type(peak) is int and 0 <= peak <= limits["job_bytes"]
            and type(exit_code) is int and -(2**31) <= exit_code < 2**32
            and (failure is None or isinstance(failure, str) and bool(failure)),
            "impossible execution metrics")
    require(seconds <= limits["seconds_per_attempt"] or failure in ("timeout", "output limit"),
            "duration exceeds budget without a timeout or output-limit receipt")
    if row["event"] == "checkpoint":
        require(exit_code == 0 and failure is None, "checkpoint reports a failed execution")


def validate_v2(rows, task, expected, references=None, now=None):
    validate_expected(expected)
    latest = (now or datetime.now(timezone.utc)) + timedelta(minutes=5)
    last = datetime(2020, 1, 1, tzinfo=timezone.utc)
    outstanding = None
    checkpoints = 0
    for index, row in enumerate(rows):
        require(row.get("schema") == SCHEMA and row.get("run") == expected["run"],
                "event version or run identity differs")
        stamp = row.get("utc")
        require(isinstance(stamp, str)
                and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z", stamp),
                "invalid UTC timestamp")
        instant = datetime.fromisoformat(stamp[:-1] + "+00:00")
        require(last <= instant <= latest, "nonmonotonic or future timestamp")
        last = instant
        require(checkpoints < len(task["steps"]), "event after complete history")
        if index == 0:
            require(row.get("environment") == expected["environment"],
                    "recorded environment differs from independent expectations")
            require(canonical(row.get("request")) == canonical(task), "recorded task bytes differ")
        kind = row.get("event")
        fields = EVENT_FIELDS.get(kind)
        if kind == "dead_letter" and outstanding is not None:
            fields = EVENT_FIELDS["failed"]
        require(fields is not None and set(row) == fields | {
            "schema", "run", "utc", "event", "parent", "manifest", "certification"},
            "unexpected event fields")
        if kind == "start":
            outstanding = instant
        if "metrics" in row or kind == "checkpoint" or kind == "failed" or (
                kind == "dead_letter" and outstanding is not None):
            outcome_metrics(row, task["limits"])
            seconds = row["metrics"].get("seconds")
            require(seconds is None or (outstanding is not None and
                    seconds <= (instant - outstanding).total_seconds() + 0.1),
                    "duration exceeds event interval")
        if kind in ("checkpoint", "failed", "interrupted", "dead_letter"):
            outstanding = None
        checkpoints += kind == "checkpoint"
    return validate_journal(rows, task, references)


def inventory(folder, limit, recover=False):
    rows, head, used, committed, pending = [], None, 0, [], []
    with os.scandir(folder) as scan:
        for count, entry in enumerate(scan, 1):
            require(count <= MAX_FILES, "quarantine entry limit exceeded")
            # DirEntry.stat does not populate st_nlink on Windows.
            stat = os.stat(entry.path, follow_symlinks=False)
            require(entry.is_file(follow_symlinks=False) and stat.st_nlink == 1
                    and not getattr(stat, "st_file_attributes", 0) & 0x400,
                    "unexpected special quarantine entry")
            used += stat.st_size
            require(used <= limit, "quarantine budget exceeded")
            if EVENT.fullmatch(entry.name):
                committed.append(entry.name)
            elif PENDING.fullmatch(entry.name) and recover:
                pending.append(entry.name)
            else:
                require(entry.name == "writer.lock" and stat.st_size == 0 or
                        re.fullmatch(r"[0-9a-f]{64}\.abandoned", entry.name),
                        "unexpected quarantine entry")
    require(len(pending) <= 1, "multiple temporary journal entries")
    for index, name in enumerate(sorted(committed)):
        with (folder / name).open("rb") as stream:
            data = stream.read(limit + 1)
        digest = sha(data)
        require(len(data) <= limit and name == f"{index:04}-{digest}.event", "broken journal filename")
        row = decode(data)
        require(row.get("parent") == head, "broken journal parent")
        rows.append(row)
        head = digest
    return rows, head, used, pending


class Anchor:
    """One run in a pre-provisioned store. SQLite durably serializes compare-and-set."""

    def __init__(self, path, run):
        self.path, self.run = path, run

    @classmethod
    def provision(cls, path, run):
        require(is_hash(run), "invalid run identity")
        with path.open("xb"):
            pass
        anchor = cls(path, run)
        with closing(anchor.connect()) as db, db:
            db.execute("CREATE TABLE commitment (id INTEGER PRIMARY KEY CHECK(id=1), run TEXT, "
                       "count INTEGER, head TEXT, pending TEXT)")
            db.execute("INSERT INTO commitment VALUES (1, ?, 0, NULL, NULL)", (run,))
        return anchor

    def connect(self):
        db = sqlite3.connect(self.path.resolve().as_uri() + "?mode=rw", uri=True, timeout=3)
        db.execute("PRAGMA synchronous=EXTRA")
        return db

    def read(self, db=None):
        if db is None:
            with closing(self.connect()) as connection:
                return self.read(connection)
        run, count, head, pending = db.execute(
            "SELECT run, count, head, pending FROM commitment WHERE id=1").fetchone()
        require(run == self.run and type(count) is int and 0 <= count <= MAX_FILES
                and (is_hash(head) if count else head is None)
                and (pending is None or is_hash(pending)), "invalid anchor commitment")
        return count, head, pending

    def update(self, before, after):
        with closing(self.connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            require(self.read(db) == before, "anchor changed concurrently")
            db.execute("UPDATE commitment SET count=?, head=?, pending=? WHERE id=1", after)


class Journal:
    """Requires the Windows writer lock. Never dispatch until a start is committed."""

    def __init__(self, folder, limit, anchor, validate):
        self.folder, self.limit, self.anchor, self.validate = folder, limit, anchor, validate
        require(not anchor.path.resolve().is_relative_to(folder.resolve()), "anchor must be outside journal")
        self.events, self.head, self.used, temps = inventory(folder, limit, recover=True)
        validate(self.events)
        count, head, pending = anchor.read()
        if pending is not None:
            if len(self.events) == count and self.head == head:
                temp = self.folder / f"{count:04}-{pending}.pending"
                require(temps == [temp.name], "prepared event missing")
                with temp.open("rb") as stream:
                    data = stream.read(limit + 1)
                require(sha(data) == pending and len(data) <= limit, "prepared event differs")
                row = decode(data)
                require(row.get("parent") == head, "prepared parent differs")
                validate(self.events + [row])
                self.publish(temp)
                self.events.append(row)
                self.head = pending
                temps = []
            else:
                require(not temps and len(self.events) == count + 1 and self.head == pending
                        and self.events[-1]["parent"] == head, "prepared journal differs")
            anchor.update((count, head, pending), (count + 1, pending, None))
        else:
            require((len(self.events), self.head) == (count, head), "journal rolled back or forked")
        if temps:
            temp = self.folder / temps[0]
            require(temp.name.startswith(f"{count:04}-"), "unexpected pending ordinal")
            with temp.open("rb") as stream:
                data = stream.read(limit + 1)
            archived = self.folder / (sha(data) + ".abandoned")
            require(not archived.exists(), "duplicate abandoned evidence requires review")
            temp.rename(archived)

    def publish(self, temp):
        target = temp.with_suffix(".event")
        require(not target.exists(), "event already exists")
        temp.rename(target)

    def append(self, row):
        self.validate(self.events + [row])
        data = canonical(row)
        count, head = len(self.events), self.head
        with os.scandir(self.folder) as entries:
            require(len(list(islice(entries, MAX_FILES))) < MAX_FILES
                    and self.used + len(data) <= self.limit, "journal budget exceeded")
        digest = sha(data)
        temp = self.folder / f"{count:04}-{digest}.pending"
        with temp.open("xb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        self.anchor.update((count, head, None), (count, head, digest))
        self.publish(temp)
        self.anchor.update((count, head, digest), (count + 1, digest, None))
        self.events.append(row)
        self.head = digest
        self.used += len(data)
