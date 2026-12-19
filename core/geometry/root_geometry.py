"""Exact, immutable geometry data with no renderer or application dependencies."""
from dataclasses import dataclass
from fractions import Fraction
import json
from typing import TypeAlias

Root: TypeAlias = tuple[Fraction, ...]
SNAPSHOT_SCHEMA = "pan.root-geometry/v1"


def inner_product(left: Root, right: Root) -> Fraction:
    return sum((a * b for a, b in zip(left, right, strict=True)), Fraction(0))


def axis_pair(dimension: int, i: int, j: int, a: int, b: int) -> Root:
    coordinates = [Fraction(0)] * dimension
    coordinates[i], coordinates[j] = Fraction(a), Fraction(b)
    return tuple(coordinates)


@dataclass(frozen=True, slots=True)
class RootGeometry:
    """A finite root system in an explicitly specified coordinate order.

    Only advertise a default adjacency product when the module defines one.
    Simple roots and reflections are optional capabilities.
    """
    key: str
    rank: int
    dimension: int
    roots: tuple[Root, ...]
    construction: str
    validation_suite: str
    simple_roots: tuple[Root, ...] = ()
    supports_reflection: bool = False
    adjacency_product: Fraction | None = None

    @property
    def root_count(self) -> int:
        return len(self.roots)

    def root(self, index: int) -> Root:
        if type(index) is not int or not 0 <= index < self.root_count:
            raise IndexError("root index outside geometry")
        return self.roots[index]

    def root_id(self, index: int) -> str:
        self.root(index)
        return f"{self.key}:{index}"

    def dot(self, left: int, right: int) -> Fraction:
        return inner_product(self.root(left), self.root(right))

    def norm_squared(self, index: int) -> Fraction:
        return self.dot(index, index)

    def neighbors(self, index: int, product: Fraction | None = None) -> tuple[int, ...]:
        root = self.root(index)
        product = self.adjacency_product if product is None else product
        if product is None:
            raise ValueError("an inner product is required for this geometry")
        return tuple(i for i, other in enumerate(self.roots)
                     if i != index and inner_product(root, other) == product)

    def reflect(self, index: int, normal: int) -> int:
        """Return the index of the input root reflected in the normal's hyperplane."""
        if not self.supports_reflection:
            raise NotImplementedError("this geometry does not provide reflections")
        vector, axis = self.root(index), self.root(normal)
        coefficient = 2 * inner_product(vector, axis) / inner_product(axis, axis)
        return self.roots.index(tuple(x - coefficient * a
                                      for x, a in zip(vector, axis, strict=True)))

    def serialize(self) -> str:
        """Return a deterministic JSON snapshot of the exact data and capabilities."""
        return json.dumps({
            "schema": SNAPSHOT_SCHEMA,
            "geometry": self.key,
            "rank": self.rank,
            "dimension": self.dimension,
            "rootCount": self.root_count,
            "roots": [{"id": self.root_id(i), "coordinates": [str(x) for x in root]}
                      for i, root in enumerate(self.roots)],
            "simpleRootIds": [self.root_id(self.roots.index(root)) for root in self.simple_roots],
            "reflection": self.supports_reflection,
            "adjacencyProduct": (None if self.adjacency_product is None
                                 else str(self.adjacency_product)),
            "validation": {"construction": self.construction, "suite": self.validation_suite},
        }, sort_keys=True, separators=(",", ":"))
