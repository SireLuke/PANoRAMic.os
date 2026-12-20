"""Independent check of the one archived Vera receipt and its final replay chain.

Uses only the standard library and does not import the adapter, verifier or harness.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).parent
SOURCE_ID = "vera-rlm-001b/archived-stale-review/v1"
ARCHIVE_PIN = "37c514f097e9b574c4d4c2efbcc796e800da942b15deac4766146dad69ca29a6"
RECEIPT_PIN = "3ba397c0d4d2d91f75cd4ac062377cc70a3b2668b05e9a473bc20aaebf3d7078"
SANITIZED_PIN = "334d436fc7acb2517cd1f92a148941e36a34dc8e5a7a8579f043bec82b5e0ce2"
STALE = "exclusion-review-r1"
LEGACY = "pan.vera/withdrawal-replay/v1"
HARDENED = "pan.vera/withdrawal-replay/v2"
# Derived from the audited and hardened source files, not taken from a supplied journal.
EXPECTED_CONTRACTS = {
    LEGACY: (
        "pan.vera-rlm-001/v2",
        "7baa5dcab0b7a83b9048eb8bdc89b44f9b7fd36f19acd2acc7b176e465cb0852",
        "743ce78af724178f6bdce117df7cd62a6a85fc96572a4e3990682060163f276e",
    ),
    HARDENED: (
        "pan.vera-rlm-001/v3",
        "dfd5a7f2c2aed886549446f1a3f08e62cd6fd47547b19e2d923b6a68528ab7dd",
        "441e53b4ef53314c0724a8955e31483f685db4d34c3e5288fc68d23ec0abf8b8",
    ),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fingerprint(value):
    return sha256(json.dumps(value, ensure_ascii=True, allow_nan=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8")).hexdigest()


def read_bytes(path):
    with path.open("rb") as stream:
        data = stream.read(65_537)
    require(len(data) <= 65_536, "evidence exceeds read cap")
    return data


def read_json(path):
    return json.loads(read_bytes(path))


def verify_original(source, archive_path):
    raw = read_bytes(archive_path)
    require(sha256(raw).hexdigest() == ARCHIVE_PIN, "original archive fingerprint mismatch")
    archive = json.loads(raw)
    head = "0" * 64
    for row in archive["history"]:
        require(row["previous"] == head, "original archive predecessor mismatch")
        head = fingerprint(row)
    require(head == archive["head"] == source["archive_head"], "original archive head mismatch")

    row = archive["history"][16]
    prior = archive["history"][15]
    status = row["status"]
    task, kind, revision = row["reference"].rsplit("/", 2)
    # Independently apply Vera's linked-next-revision rule to this one restore.
    require(task == row["task"] == prior["task"] and kind == "verified-568", "unrelated review")
    require(status["revision"] == prior["status"]["revision"] == int(revision),
            "archive does not contain the stale replay")
    require(status["evidence"] == prior["status"]["evidence"] == "PAPA/3/568/disputed",
            "archive dependency was not still disputed")
    require(status["state"] == prior["status"]["state"] == "withdrawn", "archive restored participation")
    require(row["event"] == "restore" and row["reason"] == "no_verified_change",
            "unexpected original verdict")
    require(fingerprint(row) == source["row_sha256"] and row["previous"] == source["previous"]
            and source["review_revision"] == int(revision), "projection differs from the archived row")


def verify_replay(source, artifact):
    require(fingerprint(source) == SANITIZED_PIN, "unexpected sanitized fingerprint")
    require(source["schema"] == "pan.vera/withdrawal-receipt-projection/v1"
            and source["archive_sha256"] == ARCHIVE_PIN and source["row_index"] == 16
            and source["row_sha256"] == RECEIPT_PIN, "unexpected source receipt")
    require(source["event"] == "restore" and source["same_scope"] is True
            and source["dependency"] == "exclusion-568" and source["dependency_state"] == "disputed"
            and source["receipt_state"] == "withdrawn" and source["reason"] == "no_verified_change"
            and source["current_revision"] == source["review_revision"] == 1,
            "receipt does not establish that the review predates the required next revision")
    version = artifact["schema"]
    require(version in EXPECTED_CONTRACTS, "unexpected replay artifact")
    checkpoint_schema, worker_pin, verifier_pin = EXPECTED_CONTRACTS[version]
    rows = artifact["receipts"]
    # This case has one delegated leaf, one real interrupted attempt and two stale proposals.
    sequence = [(row["event"], row["task"], row.get("call")) for row in rows]
    require(sequence == [
        ("initialized", "r", None), ("delegated", "r", None),
        ("worker_started", "r0", 1), ("verifier_rejected", "r0", 1),
        ("worker_started", "r0", 2), ("interrupted", "r0", 2),
        ("worker_started", "r0", 3), ("verifier_rejected", "r0", 3),
        ("child_failed", "r", None),
    ], "unexpected event order, retry count or acceptance")
    config = rows[0]["configuration"]
    source_pin = fingerprint(source)
    if version == HARDENED:
        source_pin = fingerprint({
            "schema": "pan.vera/source-commitment/v1",
            "source": SOURCE_ID,
            "provenance_pin": source_pin,
            "records": [[STALE, "stale"], ["current-exclusion", source["dependency_state"]],
                        ["participation", source["receipt_state"]]],
        })
    require(config.get("worker_contract_pin") == worker_pin, "unexpected canonical worker contract pin")
    require(config.get("verifier_contract_pin") == verifier_pin, "unexpected canonical verifier contract pin")
    require(config == {
        "schema": checkpoint_schema,
        "source": SOURCE_ID,
        "source_pin": source_pin,
        "limits": {"depth": 2, "attempts": 3, "calls": 3},
        "worker_identity": "vera-rlm-001b/stale-review-control/v1",
        "worker_contract_pin": worker_pin,
        "verifier_contract_pin": verifier_pin,
    }, "unexpected replay configuration")
    config_pin = fingerprint(config)
    require(rows[1]["span"] == [0, 3] and rows[1]["children"] == ["r0", "r1"]
            and rows[-1]["children"] == ["r0", "r1"], "delegation shape differs")

    head = "0" * 64
    for number, row in enumerate(rows, start=1):
        require(row["source"] == SOURCE_ID and row["source_pin"] == source_pin
                and row["config_pin"] == config_pin, "source or configuration pin drift")
        head = fingerprint([head, row])
        if number == 5:
            require(artifact["interruption"] == {
                "exit_code": 17, "calls": 2, "in_flight": {"call": 2, "task": "r0"},
                "root_status": "waiting", "receipt_count": 5, "head": head,
            }, "durable interruption checkpoint differs")
    require(artifact["head"] == head, "final replay head mismatch")
    for number, feedback in [(2, None), (4, "verifier_rejected"), (6, "interrupted")]:
        row = rows[number]
        require(row["context"] == {
            "task": "r0", "span": [0, 1], "fixture": SOURCE_ID, "source_pin": source_pin,
            "records": [{"id": STALE, "status": "stale"}], "feedback": feedback,
        } and row["tool"] == "select_fixture_evidence"
                and row["worker_identity"] == config["worker_identity"], "worker scope or provenance differs")
    for number, exhausted in [(3, False), (7, True)]:
        require(rows[number]["proposal"] == {"count": 1, "evidence": [STALE]}
                and rows[number]["exhausted"] is exhausted, "same stale proposal did not fail closed")
    require(rows[5]["exhausted"] is False and "proposal" not in rows[5],
            "interrupted call was silently reused or given a result")

    final = artifact["final"]
    require(artifact["resume_exit_code"] == artifact["terminal_replay_exit_code"] == 0
            and final["calls"] == 3 and final["in_flight"] is None
            and final["config_pin"] == config_pin and final["receipts"] == len(rows)
            and final["receipt_count"] == len(rows)
            and all(final[key] == value for key, value in config.items()), "final replay state differs")
    require(set(final["tasks"]) == {"r", "r0", "r1"}, "unexpected task set")
    for task, span, state, attempts, feedback in (
        ("r", [0, 3], "failed", 0, None), ("r0", [0, 1], "failed", 3, "verifier_rejected"),
        ("r1", [1, 3], "ready", 0, None),
    ):
        require(final["tasks"][task] == {
            "span": span, "status": state, "attempts": attempts, "feedback": feedback,
        }, "a blocked task acquired a result or changed state")
    return head


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path)
    parser.add_argument("--archive", type=Path, help="optional original local withdrawal.json, read only")
    args = parser.parse_args()
    source = read_json(HERE / "sanitized_receipt.json")
    if args.archive:
        verify_original(source, args.archive)
    head = verify_replay(source, read_json(args.replay))
    print(f"PASS: 9 chained receipts, same stale review rejected before and after restart, head {head}")


if __name__ == "__main__":
    main()
