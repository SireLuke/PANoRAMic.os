"""Run with python -m unittest discover -s experiments/leech24_cov_001 -p 'test_localized_transport.py'."""
import random
import unittest

import numpy as np

from localized_transport import apply, cut_product, rank, transport


class TransportTests(unittest.TestCase):
    def test_deficient_restrictions_extend_to_invertible_map(self):
        x = np.array([1, 2, 3, 4], dtype=np.uint32)
        y = np.array([6, 4, 2, 1], dtype=np.uint32)
        keep = np.array([True, True, True, False])
        report, delta = transport(x, y, keep, 3)
        self.assertEqual([report[key] for key in ("x_rank", "y_rank", "joint_rank")], [2, 2, 2])
        self.assertEqual(rank(report["a_rows"]), 3)
        np.testing.assert_array_equal(apply(y, report["a_rows"]) ^ x, delta)
        self.assertFalse(delta[keep].any())

    def test_all_coordinates_vacuous(self):
        x = np.array([1, 2], dtype=np.uint32)
        y = x[::-1]
        report, _ = transport(x, y, np.zeros(2, dtype=bool), 2)
        self.assertTrue(report["vacuous"])
        self.assertEqual(report["joint_rank"], 0)
        self.assertEqual(rank(report["a_rows"]), 2)

    def test_matches_brute_force_gl3(self):
        rng = random.Random(123)
        grid = np.ndindex((8, 8, 8))
        invertible = [a for a in grid if rank(a) == 3]
        keep = np.array([True, True, True, False])
        for _ in range(120):
            x, y = (np.array(rng.choices(range(8), k=4), dtype=np.uint32) for _ in range(2))
            expected = any(np.array_equal(apply(y[keep], a), x[keep]) for a in invertible)
            _, delta = transport(x, y, keep, 3)
            self.assertEqual(delta is not None, expected)

    def test_cut_product_uses_ambient_index_order(self):
        cut = np.array([[True, False], [True, True]])
        lanes = np.array([1, 2, 4, 8], dtype=np.uint32)
        np.testing.assert_array_equal(cut_product(cut, lanes, [1, 3], np.array([0, 2])),
                                      [10, 1, 8, 5])


if __name__ == "__main__":
    unittest.main()
