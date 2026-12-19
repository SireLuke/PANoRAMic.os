"""F4 in R^4 with long squared norm 2 and short squared norm 1."""
from fractions import Fraction
from itertools import product

from .d4 import signed_coordinate_pairs
from .root_geometry import RootGeometry, axis_pair


def build_f4() -> RootGeometry:
    axis_roots = tuple(tuple(Fraction(sign if i == j else 0) for j in range(4))
                       for i in range(4) for sign in (-1, 1))
    half = Fraction(1, 2)
    half_roots = tuple(product((-half, half), repeat=4))
    return RootGeometry(
        key="f4", rank=4, dimension=4,
        roots=signed_coordinate_pairs() + axis_roots + half_roots,
        simple_roots=(axis_pair(4, 1, 2, 1, -1), axis_pair(4, 2, 3, 1, -1),
                      axis_roots[7], (half, -half, -half, -half)),
        supports_reflection=True,
        construction="signed coordinate pairs, unit axes and all half-sign vectors",
        validation_suite="tests.test_root_geometry.F4Tests",
    )
