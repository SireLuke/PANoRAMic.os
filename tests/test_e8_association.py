"""Regression fence for the audited E8 enumeration and association scheme."""
from hashlib import sha256
from unittest import TestCase

from core.geometry.e8_root_system import e8_roots_exact

# Indexed by x·y, then by x·z and y·z in order (-2, -1, 0, 1, 2).
# The derivation and representative pairs are in docs/PAN_VL_003_GEOMETRY.md.
INTERSECTION = {
    -2: ((0, 0, 0, 0, 1), (0, 0, 0, 56, 0), (0, 0, 126, 0, 0),
         (0, 56, 0, 0, 0), (1, 0, 0, 0, 0)),
    -1: ((0, 0, 0, 1, 0), (0, 1, 27, 27, 1), (0, 27, 72, 27, 0),
         (1, 27, 27, 1, 0), (0, 1, 0, 0, 0)),
    0: ((0, 0, 1, 0, 0), (0, 12, 32, 12, 0), (1, 32, 60, 32, 1),
        (0, 12, 32, 12, 0), (0, 0, 1, 0, 0)),
    1: ((0, 1, 0, 0, 0), (1, 27, 27, 1, 0), (0, 27, 72, 27, 0),
        (0, 1, 27, 27, 1), (0, 0, 0, 1, 0)),
    2: ((1, 0, 0, 0, 0), (0, 56, 0, 0, 0), (0, 0, 126, 0, 0),
        (0, 0, 0, 56, 0), (0, 0, 0, 0, 1)),
}


class E8AssociationTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.roots = e8_roots_exact()

    def test_audited_order_and_coordinates(self):
        doubled = [x * 2 for root in self.roots for x in root]
        self.assertTrue(all(x in {-2, -1, 0, 1, 2} for x in doubled))
        self.assertEqual(
            sha256(bytes(int(x) + 2 for x in doubled)).hexdigest(),
            "740e91eb153c63c7e3551884bbf8e28e45aa7a9468791ee1e3ecf2cf90ba6c6c",
        )

    def test_all_ordered_pair_intersection_numbers(self):
        vectors = [tuple(int(2 * x) for x in root) for root in self.roots]
        gram = [[sum(a * b for a, b in zip(x, y, strict=True)) for y in vectors]
                for x in vectors]
        masks = []
        for row in gram:
            relation = [0] * 5
            for j, value in enumerate(row):
                self.assertIn(value, {-8, -4, 0, 4, 8})
                relation[value // 4 + 2] |= 1 << j
            self.assertEqual(tuple(mask.bit_count() for mask in relation), (1, 56, 126, 56, 1))
            masks.append(relation)
        for i, row in enumerate(gram):
            for j, value in enumerate(row):
                inner = value // 4
                actual = tuple(tuple((left & right).bit_count() for right in masks[j])
                               for left in masks[i])
                self.assertEqual(actual, INTERSECTION[inner], (i, j, inner))
