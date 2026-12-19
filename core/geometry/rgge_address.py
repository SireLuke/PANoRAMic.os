"""Bounded paths using the RGGE-001 lexicographic doubled E8 seed order."""
from dataclasses import dataclass
from itertools import islice
from typing import Iterator

BRANCHING = 240
MAX_DEPTH = 4
MAX_VISITS = 4096
_HEADER = b"RGGE\x01"
MAX_ADDRESS_BYTES = len(_HEADER) + MAX_DEPTH


@dataclass(frozen=True, slots=True)
class RGGEAddress:
    path: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        if type(self.path) is not tuple or len(self.path) > MAX_DEPTH:
            raise ValueError("RGGE path must be a tuple at or below the depth limit")
        if any(type(index) is not int or not 0 <= index < BRANCHING for index in self.path):
            raise ValueError("RGGE branch index must be an integer in 0..239")

    def parent(self) -> "RGGEAddress | None":
        return RGGEAddress(self.path[:-1]) if self.path else None

    def child(self, index: int) -> "RGGEAddress":
        return RGGEAddress(self.path + (index,))

    def children(self) -> Iterator["RGGEAddress"]:
        if len(self.path) < MAX_DEPTH:
            for index in range(BRANCHING):
                yield self.child(index)

    def serialize(self) -> bytes:
        return _HEADER + bytes(self.path)

    @classmethod
    def deserialize(cls, encoded: bytes) -> "RGGEAddress":
        if (type(encoded) is not bytes or len(encoded) > MAX_ADDRESS_BYTES
                or not encoded.startswith(_HEADER)):
            raise ValueError("invalid RGGE address format or length")
        return cls(tuple(encoded[len(_HEADER):]))

    def walk(self, *, max_depth: int = MAX_DEPTH, max_visits: int = MAX_VISITS) -> Iterator["RGGEAddress"]:
        """Preorder prefix including self, with an absolute depth and visit cap.

        Each step appends exactly one branch to a unique prefix. Consequently,
        different edges cannot reach the same address and cycles cannot occur.
        """
        if type(max_depth) is not int or not len(self.path) <= max_depth <= MAX_DEPTH:
            raise ValueError("walk depth must cover the start and respect the absolute limit")
        if type(max_visits) is not int or not 1 <= max_visits <= MAX_VISITS:
            raise ValueError("walk visit budget outside bounds")

        def visit(address: RGGEAddress) -> Iterator[RGGEAddress]:
            yield address
            if len(address.path) < max_depth:
                for child in address.children():
                    yield from visit(child)

        return islice(visit(self), max_visits)
