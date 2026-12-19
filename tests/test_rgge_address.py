"""Reproducible finite-address fixtures and compatibility with RGGE-001."""
from unittest import TestCase

from core.geometry.e8_root_system import e8_roots_exact
from core.geometry.rgge_address import BRANCHING, MAX_ADDRESS_BYTES, MAX_DEPTH, MAX_VISITS, RGGEAddress
from experiments.rgge_001.rgge import ROOTS


class RGGEAddressTests(TestCase):
    def test_versioned_wire_fixtures_and_seed_index_order(self):
        sorted_doubled = tuple(sorted(tuple(int(2 * x) for x in root) for root in e8_roots_exact()))
        self.assertEqual(sorted_doubled, ROOTS)
        for path, encoded in (
            ((), "5247474501"),
            ((0, 239, 17), "524747450100ef11"),
            ((7, 7, 7, 7), "524747450107070707"),
        ):
            with self.subTest(path=path):
                address = RGGEAddress(path)
                self.assertEqual(address.serialize().hex(), encoded)
                self.assertEqual(RGGEAddress.deserialize(bytes.fromhex(encoded)), address)
        self.assertEqual(MAX_ADDRESS_BYTES, 9)

    def test_children_are_unique_and_parent_is_inverse(self):
        root = RGGEAddress()
        self.assertIsNone(root.parent())
        children = list(root.children())
        self.assertEqual([child.path for child in children], [(i,) for i in range(240)])
        self.assertEqual(BRANCHING, 240)
        self.assertTrue(all(child.parent() == root for child in children))
        leaf = RGGEAddress((239,) * MAX_DEPTH)
        self.assertEqual(leaf.parent(), RGGEAddress((239, 239, 239)))
        self.assertEqual(list(leaf.children()), [])
        with self.assertRaises(ValueError):
            leaf.child(0)

    def test_lazy_walk_order_depth_and_budget(self):
        root = RGGEAddress()
        walk = root.walk(max_depth=2, max_visits=4)
        self.assertIs(iter(walk), walk)
        self.assertEqual([a.path for a in walk], [(), (0,), (0, 0), (0, 1)])
        self.assertEqual(len(list(root.walk(max_depth=1))), 241)
        capped = list(root.walk())
        self.assertEqual(len(capped), MAX_VISITS)
        self.assertEqual(len(set(capped)), MAX_VISITS)
        self.assertEqual(max(len(address.path) for address in capped), MAX_DEPTH)

    def test_invalid_bounds_and_encodings(self):
        root = RGGEAddress()
        for path in ([0], (False,), (240,), (-1,), (0,) * (MAX_DEPTH + 1)):
            with self.subTest(path=path), self.assertRaises(ValueError):
                RGGEAddress(path)
        for encoded in (b"", b"RGGE\x02", b"RGGE\x01\xf0", b"RGGE\x01" + bytes(5),
                        bytearray(root.serialize())):
            with self.subTest(encoded=encoded), self.assertRaises(ValueError):
                RGGEAddress.deserialize(encoded)
        for kwargs in ({"max_depth": -1}, {"max_depth": MAX_DEPTH + 1},
                       {"max_visits": MAX_VISITS + 1}, {"max_visits": 0}, {"max_visits": True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                root.walk(**kwargs)
        with self.assertRaises(ValueError):
            root.child(0).walk(max_depth=0)
