"""Step 4 storage, corruption and checked retrieval. Bit zero is the low bit."""
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations

from step3.golay_memory_address import CODEWORDS

LOW = (1 << 12) - 1
METHODS = ("A24", "A12", "B", "C", "D", "E", "F", "G")
BITS = dict(zip(METHODS, (76, 76, 88, 88, 88, 152, 168, 232)))


def syndrome(word):
    return (word ^ CODEWORDS[word >> 12]) & LOW


def leaders():
    corrections = {}
    for weight in range(4):
        for positions in combinations(range(24), weight):
            error = sum(1 << p for p in positions)
            key = syndrome(error)
            if key in corrections:
                raise ValueError("nonunique radius-three syndrome")
            corrections[key] = error
    return corrections


LEADERS = leaders()


def decode(word):
    correction = LEADERS.get(syndrome(word))
    return None if correction is None else (word ^ correction) >> 12


def digest(data):
    return int.from_bytes(sha256(data).digest()[:8], "little")


def encode_tag(tag):
    return sum(CODEWORDS[(tag >> (12*i)) & LOW] << (24*i) for i in range(6))


def decode_tag(word):
    tag = 0
    for i in range(6):
        value = decode((word >> (24*i)) & 0xffffff)
        if value is None:
            return None, "tag_decode"
        tag |= value << (12*i)
    if tag >> 64:
        return None, "padding"
    return tag, None


def address(method, requested, error):
    if method.startswith("A"):
        return requested ^ (error & LOW)
    if method == "B":
        # Each differing pair contributes one unavoidable mismatch.
        # The supplied nearest-neighbor loop keeps its first minimizer.
        return requested ^ (error >> 12)
    return decode(CODEWORDS[requested] ^ error)


@dataclass(frozen=True)
class Record:
    data: bytes
    tag: int
    protected: int


def store(size):
    records = []
    for i in range(size):
        data = f"memory chunk {i}: fact-{i*37%1000}".encode()
        tag = digest(data)
        records.append(Record(data, tag, encode_tag(tag)))
    assert len({r.tag for r in records}) == size
    return records


@dataclass(frozen=True)
class Fault:
    window: int = 0
    confined: int = 0
    independent: int = 0
    protected: int = 0
    traveling: int = 0
    payload: int = 0


def retrieve(records, method, request, fault, substitute=None):
    """The scoring oracle keeps request even when both input paths change."""
    sent = request if substitute is None else substitute
    mask = fault.confined if method == "A12" else fault.window
    got = address(method, sent, mask)
    if got is None:
        return "address_decode"
    if got >= len(records):
        return "missing"
    fetched = records[got]
    data = fetched.data
    if fault.payload:
        data = (int.from_bytes(data, "little") ^ fault.payload).to_bytes(len(data), "little")
    actual = digest(data)
    failures = []
    if method != "C":
        expected = records[sent].tag ^ fault.independent
        if method in ("F", "G"):
            expected, reason = decode_tag(records[sent].protected ^ fault.protected)
            if reason:
                failures.append(reason)
        if expected is not None and actual != expected:
            failures.append("independent")
    if method in ("C", "E", "G") and actual != fetched.tag ^ fault.traveling:
        failures.append("traveling")
    if failures:
        return "+".join(failures)
    if got != request or data != records[request].data:
        return "silent_wrong"
    return "exact"
