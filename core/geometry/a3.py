"""A3 in the sum-zero hyperplane of R^4."""
from fractions import Fraction
from itertools import permutations

from .root_geometry import RootGeometry, axis_pair


def build_a3() -> RootGeometry:
    return RootGeometry(
        key="a3", rank=3, dimension=4,
        roots=tuple(axis_pair(4, i, j, 1, -1) for i, j in permutations(range(4), 2)),
        simple_roots=tuple(axis_pair(4, i, i + 1, 1, -1) for i in range(3)),
        supports_reflection=True,
        adjacency_product=Fraction(1),
        construction="ordered coordinate differences in the sum-zero hyperplane",
        validation_suite="tests.test_root_geometry.A3Tests",
    )
