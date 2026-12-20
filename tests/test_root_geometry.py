"""Independent exact structural checks for each registry module."""
from collections import Counter
from dataclasses import FrozenInstanceError
from fractions import Fraction as Q
import json
from unittest import TestCase

from core.geometry.a3 import build_a3
from core.geometry.d4 import build_d4
from core.geometry.e8_root_system import e8_roots_exact, e8_simple_roots_exact
from core.geometry.e8_weyl_orbits import E8WeylAction
from core.geometry.f4 import build_f4
from core.geometry.registry import GEOMETRY_REGISTRY, build_e8, deserialize_geometry
from core.geometry.root_geometry import inner_product


def verify_reflections(test, geometry, orbit_sizes):
    size = geometry.root_count
    for normal in range(size):
        image = tuple(geometry.reflect(i, normal) for i in range(size))
        test.assertEqual(set(image), set(range(size)))
        test.assertEqual(image[normal], geometry.roots.index(tuple(-x for x in geometry.root(normal))))
        for i, reflected in enumerate(image):
            test.assertEqual(image[reflected], i)
            test.assertEqual(geometry.norm_squared(reflected), geometry.norm_squared(i))

    simple = tuple(geometry.roots.index(root) for root in geometry.simple_roots)
    unseen = set(range(size))
    sizes = []
    while unseen:
        seed = min(unseen)
        pending = [seed]
        unseen.remove(seed)
        count = 0
        while pending:
            current = pending.pop()
            count += 1
            for normal in simple:
                neighbor = geometry.reflect(current, normal)
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    pending.append(neighbor)
        sizes.append(count)
    test.assertEqual(sorted(sizes), orbit_sizes)


def verify_simple_gram(test, geometry, expected):
    # Each prescribed Gram matrix is nonsingular, giving a rank lower bound.
    test.assertEqual(len(geometry.simple_roots), geometry.rank)
    test.assertTrue(set(geometry.simple_roots) <= set(geometry.roots))
    test.assertEqual(tuple(tuple(inner_product(x, y) for y in geometry.simple_roots)
                           for x in geometry.simple_roots), expected)


def verify_enumeration(test, build, rank, dimension, size):
    geometry = build()
    test.assertEqual((geometry.rank, geometry.dimension, geometry.root_count),
                     (rank, dimension, size))
    test.assertEqual(len(set(geometry.roots)), size)
    test.assertTrue(all(len(root) == dimension for root in geometry.roots))
    test.assertEqual(geometry.roots, build().roots)
    return geometry


class A3Tests(TestCase):
    def test_rank_enumeration_and_inner_products(self):
        geometry = verify_enumeration(self, build_a3, 3, 4, 12)
        self.assertTrue(all(sum(root) == 0 for root in geometry.roots))
        verify_simple_gram(self, geometry, ((2, -1, 0), (-1, 2, -1), (0, -1, 2)))
        for i in range(12):
            self.assertEqual(geometry.norm_squared(i), 2)
            self.assertEqual(Counter(geometry.dot(i, j) for j in range(12)),
                             {-2: 1, -1: 4, 0: 2, 1: 4, 2: 1})
            self.assertEqual(len(geometry.neighbors(i)), 4)

    def test_reflections(self):
        verify_reflections(self, build_a3(), [12])


class D4Tests(TestCase):
    def test_rank_enumeration_and_inner_products(self):
        geometry = verify_enumeration(self, build_d4, 4, 4, 24)
        verify_simple_gram(self, geometry, ((2, -1, 0, 0), (-1, 2, -1, -1),
                                          (0, -1, 2, 0), (0, -1, 0, 2)))
        self.assertEqual(Counter(tuple(i for i, x in enumerate(root) if x)
                                 for root in geometry.roots),
                         {(0, 1): 4, (0, 2): 4, (0, 3): 4, (1, 2): 4, (1, 3): 4, (2, 3): 4})
        for i in range(24):
            self.assertEqual(geometry.norm_squared(i), 2)
            self.assertEqual(Counter(geometry.dot(i, j) for j in range(24)),
                             {-2: 1, -1: 8, 0: 6, 1: 8, 2: 1})
            self.assertEqual(len(geometry.neighbors(i)), 8)

    def test_reflections(self):
        verify_reflections(self, build_d4(), [24])


class F4Tests(TestCase):
    def test_rank_enumeration_norms_and_inner_products_by_shell(self):
        geometry = verify_enumeration(self, build_f4, 4, 4, 48)
        half = Q(1, 2)
        verify_simple_gram(self, geometry, ((2, -1, 0, 0), (-1, 2, -1, 0),
                                          (0, -1, 1, -half), (0, 0, -half, 1)))
        shells = {norm: tuple(i for i in range(48) if geometry.norm_squared(i) == norm)
                  for norm in (1, 2)}
        self.assertEqual({norm: len(indices) for norm, indices in shells.items()}, {1: 24, 2: 24})
        expected = {
            (1, 1): {-1: 1, -half: 8, 0: 6, half: 8, 1: 1},
            (1, 2): {-1: 6, 0: 12, 1: 6},
            (2, 1): {-1: 6, 0: 12, 1: 6},
            (2, 2): {-2: 1, -1: 8, 0: 6, 1: 8, 2: 1},
        }
        for source in shells:
            for target in shells:
                for i in shells[source]:
                    self.assertEqual(Counter(geometry.dot(i, j) for j in shells[target]),
                                     expected[source, target])
        with self.assertRaises(ValueError):
            geometry.neighbors(0)
        self.assertEqual(len(geometry.neighbors(0, Q(1))), 14)

    def test_reflections(self):
        verify_reflections(self, build_f4(), [24, 24])


class GeometryContractTests(TestCase):
    def test_e8_adapter_preserves_order_basis_adjacency_and_weyl_generators(self):
        geometry = build_e8()
        self.assertEqual((geometry.rank, geometry.dimension, geometry.root_count), (8, 8, 240))
        self.assertEqual(geometry.roots, e8_roots_exact())
        self.assertEqual(geometry.simple_roots, e8_simple_roots_exact())
        for root, generator in zip(geometry.simple_roots, E8WeylAction.build().generators, strict=True):
            normal = geometry.roots.index(root)
            self.assertEqual(tuple(geometry.reflect(i, normal) for i in range(240)), generator)
        self.assertEqual(len(geometry.neighbors(0)), 56)

    def test_snapshots_rebuild_exactly_and_repeat_byte_for_byte(self):
        for key, build in GEOMETRY_REGISTRY.items():
            with self.subTest(geometry=key):
                geometry = build()
                snapshot = geometry.serialize()
                self.assertEqual(snapshot, build().serialize())
                self.assertEqual(deserialize_geometry(snapshot), geometry)
                self.assertEqual(deserialize_geometry(json.dumps(json.loads(snapshot), indent=2)), geometry)
                self.assertEqual(len({geometry.root_id(i) for i in range(geometry.root_count)}),
                                 geometry.root_count)
                with self.assertRaises(FrozenInstanceError):
                    geometry.rank = 0
                for invalid in (-1, True, geometry.root_count):
                    with self.assertRaises(IndexError):
                        geometry.root_id(invalid)

    def test_registered_geometry_rejects_a_valid_shaped_coordinate_edit(self):
        payload = json.loads(build_a3().serialize())
        payload["roots"][0]["coordinates"][0] = "1/2"
        with self.assertRaisesRegex(ValueError, "disagrees with registered geometry"):
            deserialize_geometry(json.dumps(payload))

    def test_deserialization_rejects_invalid_and_tampered_snapshots(self):
        for body in ("[]", "{", " " * 65537, b"{}"):
            with self.assertRaises(ValueError):
                deserialize_geometry(body)
        geometry = build_a3()
        duplicate = geometry.serialize().replace('"rank":3', '"rank":3,"rank":3')
        with self.assertRaisesRegex(ValueError, "duplicate geometry snapshot field"):
            deserialize_geometry(duplicate)
        for field, value in (("schema", "unknown"), ("geometry", "unknown"),
                             ("rootCount", 12.0), ("simpleRootIds", []), ("roots", [])):
            body = json.loads(geometry.serialize())
            body[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                deserialize_geometry(json.dumps(body))
