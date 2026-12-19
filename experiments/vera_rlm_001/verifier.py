"""Exact verifier for the pinned synthetic evidence fixture."""
from .fixture import RECORDS


def expected_result(span):
    lo, hi = span
    evidence = [name for name, status in RECORDS[lo:hi] if status == "eligible"]
    return {"count": len(evidence), "evidence": evidence}


def verifies(span, candidate):
    return (type(candidate) is dict and type(candidate.get("count")) is int
            and candidate == expected_result(span))
