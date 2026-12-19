"""Public, synthetic evidence. No Vera data or private receipts enter the worker."""
from hashlib import sha256
import json

FIXTURE_ID = "vera-rlm-001/eligible-records/v1"
RECORDS = (
    ("item-01", "eligible"), ("item-02", "ineligible"),
    ("item-03", "revoked"), ("item-04", "eligible"),
    ("item-05", "ineligible"), ("item-06", "eligible"),
    ("item-07", "eligible"), ("item-08", "ineligible"),
)


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


SOURCE_PIN = sha256(encode(RECORDS).encode("utf-8")).hexdigest()


def expected_result(span):
    lo, hi = span
    evidence = [name for name, status in RECORDS[lo:hi] if status == "eligible"]
    return {"count": len(evidence), "evidence": evidence}


def verifies(span, candidate):
    return (type(candidate) is dict and type(candidate.get("count")) is int
            and candidate == expected_result(span))
