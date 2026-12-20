"""Read-only, allowlisted projection of one archived Vera withdrawal receipt."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from experiments.vera_rlm_001.contracts import digest, encode
from experiments.vera_rlm_001.verifier import EvidenceSource

SCHEMA = "pan.vera/withdrawal-receipt-projection/v1"
SOURCE_KEY = "vera-rlm-001b/archived-stale-review/v1"
ARCHIVE_PIN = "37c514f097e9b574c4d4c2efbcc796e800da942b15deac4766146dad69ca29a6"
SANITIZED_PIN = "334d436fc7acb2517cd1f92a148941e36a34dc8e5a7a8579f043bec82b5e0ce2"
ROW_INDEX = 16
STALE_ID = "exclusion-review-r1"
SANITIZED = Path(__file__).with_name("sanitized_receipt.json")
MAX_BYTES = 65_536


def read_bounded(path):
    with path.open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("receipt exceeds read limit")
    return data


def project_archive(path):
    raw = read_bounded(path)
    if sha256(raw).hexdigest() != ARCHIVE_PIN:
        raise ValueError("unexpected Vera archive bytes")
    archive = json.loads(raw)
    head = "0" * 64
    for row in archive["history"]:
        if row["previous"] != head:
            raise ValueError("broken source receipt chain")
        head = digest(row)
    if archive["head"] != head:
        raise ValueError("source chain head does not match")
    row = archive["history"][ROW_INDEX]
    state = row["status"]
    task, kind, revision = row["reference"].split("/")
    dependency = state["evidence"].rsplit("/", 1)
    if (task != row["task"] or kind != "verified-568" or dependency != ["PAPA/3/568", "disputed"]
            or row["event"] != "restore" or row["reason"] != "no_verified_change"
            or state["state"] != "withdrawn" or int(revision) != state["revision"]):
        raise ValueError("source is not the scoped stale review receipt")
    return {
        "schema": SCHEMA, "archive_sha256": ARCHIVE_PIN, "archive_head": head,
        "row_index": ROW_INDEX, "row_sha256": digest(row), "previous": row["previous"],
        "event": "restore", "reason": "no_verified_change", "same_scope": True,
        "dependency": "exclusion-568", "dependency_state": "disputed",
        "receipt_state": "withdrawn", "current_revision": state["revision"],
        "review_revision": int(revision),
    }


def load_source(path=SANITIZED):
    row = json.loads(read_bounded(path))
    if (row["schema"] != SCHEMA or row["archive_sha256"] != ARCHIVE_PIN or row["row_index"] != ROW_INDEX
            or row["event"] != "restore" or row["reason"] != "no_verified_change"
            or row["dependency"] != "exclusion-568" or row["dependency_state"] != "disputed"
            or row["receipt_state"] != "withdrawn" or row["same_scope"] is not True
            or type(row["review_revision"]) is not int or type(row["current_revision"]) is not int
            or row["review_revision"] != row["current_revision"]):
        raise ValueError("invalid or non-stale Vera receipt projection")
    if digest(row) != SANITIZED_PIN:
        raise ValueError("sanitized receipt fingerprint differs")
    records = ((STALE_ID, "stale"), ("current-exclusion", row["dependency_state"]),
               ("participation", row["receipt_state"]))
    return EvidenceSource(SOURCE_KEY, digest(row), records,
                          sha256(Path(__file__).read_text(encoding="utf-8").encode("utf-8")).hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    print(encode(project_archive(parser.parse_args().archive)))
