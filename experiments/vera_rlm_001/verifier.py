"""Exact eligibility checker for a bounded, pinned evidence source."""
from dataclasses import dataclass

from .contracts import digest, is_digest
from .fixture import FIXTURE_ID, RECORDS, SOURCE_PIN


@dataclass(frozen=True)
class EvidenceSource:
    key: str
    provenance_pin: str
    records: tuple[tuple[str, str], ...]
    adapter_pin: str | None = None

    def __post_init__(self):
        if (type(self.key) is not str or not self.key or not is_digest(self.provenance_pin)
                or type(self.records) is not tuple or not 1 <= len(self.records) <= 16
                or any(type(row) is not tuple or len(row) != 2
                       or any(type(field) is not str or not field for field in row)
                       for row in self.records)
                or len({name for name, _ in self.records}) != len(self.records)
                or (self.adapter_pin is None and
                    (self.key, self.provenance_pin, self.records) != (FIXTURE_ID, SOURCE_PIN, RECORDS))
                or (self.adapter_pin is not None and not is_digest(self.adapter_pin))):
            raise ValueError("invalid bounded evidence source")

    @property
    def pin(self):
        return digest({
            "schema": "pan.vera/source-commitment/v1",
            "source": self.key,
            "provenance_pin": self.provenance_pin,
            "records": self.records,
        })


FIXTURE = EvidenceSource(FIXTURE_ID, SOURCE_PIN, RECORDS)


def expected_result(span, records=RECORDS):
    lo, hi = span
    evidence = [name for name, status in records[lo:hi] if status == "eligible"]
    return {"count": len(evidence), "evidence": evidence}


def verifies(span, candidate, records=RECORDS):
    return (type(candidate) is dict and type(candidate.get("count")) is int
            and candidate == expected_result(span, records))
