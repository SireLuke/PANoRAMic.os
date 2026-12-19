"""Exact eligibility checker for a bounded, pinned evidence source."""
from dataclasses import dataclass

from .contracts import is_digest
from .fixture import FIXTURE_ID, RECORDS, SOURCE_PIN


@dataclass(frozen=True)
class EvidenceSource:
    key: str
    pin: str
    records: tuple[tuple[str, str], ...]
    adapter_pin: str | None = None

    def __post_init__(self):
        if (not is_digest(self.pin) or not 1 <= len(self.records) <= 16
                or len({name for name, _ in self.records}) != len(self.records)
                or (self.adapter_pin is None and
                    (self.key, self.pin, self.records) != (FIXTURE_ID, SOURCE_PIN, RECORDS))
                or (self.adapter_pin is not None and not is_digest(self.adapter_pin))):
            raise ValueError("invalid bounded evidence source")


FIXTURE = EvidenceSource(FIXTURE_ID, SOURCE_PIN, RECORDS)


def expected_result(span, records=RECORDS):
    lo, hi = span
    evidence = [name for name, status in records[lo:hi] if status == "eligible"]
    return {"count": len(evidence), "evidence": evidence}


def verifies(span, candidate, records=RECORDS):
    return (type(candidate) is dict and type(candidate.get("count")) is int
            and candidate == expected_result(span, records))
