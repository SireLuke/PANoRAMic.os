"""D4 in R^4."""
from fractions import Fraction
from itertools import combinations, product

from .root_geometry import Root, RootGeometry, axis_pair


def signed_coordinate_pairs() -> tuple[Root, ...]:
    return tuple(axis_pair(4, i, j, a, b)
                 for i, j in combinations(range(4), 2)
                 for a, b in product((-1, 1), repeat=2))


def build_d4() -> RootGeometry:
    return RootGeometry(
        key="d4", rank=4, dimension=4,
        roots=signed_coordinate_pairs(),
        simple_roots=tuple(axis_pair(4, i, i + 1, 1, -1) for i in range(3))
        + (axis_pair(4, 2, 3, 1, 1),),
        supports_reflection=True,
        adjacency_product=Fraction(1),
        construction="all signed pairs of distinct coordinate axes",
        validation_suite="tests.test_root_geometry.D4Tests",
    )
