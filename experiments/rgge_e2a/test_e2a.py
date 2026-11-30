"""Unit tests for RGGE-E2A (exact dihedral control).

Run: python -m unittest test_e2a -v   (from this directory)
"""
import math
import random
import unittest

import e2a
from e2a import (ELEMENTS, G, G_BAD, PERMS, ROOTS, coupled_inverse,
                 coupled_map, exact_coupled, exact_fixed,
                 exact_independent, float_point, group_checks,
                 independent_inverse, independent_map, induced_perm)


class TestGroupPresentation(unittest.TestCase):
    def test_five_checks_and_adversarial(self):
        c = group_checks()
        for key in ("g_order_exactly_12", "r_squared_is_identity",
                    "r_conjugates_g_to_inverse",
                    "exactly_24_distinct_elements",
                    "every_element_permutes_all_240_roots",
                    "generator_sign_parity_even",
                    "adversarial_single_quarter_turn_rejected",
                    "adversarial_sign_parity_odd"):
            self.assertTrue(c[key], key)
        self.assertTrue(c["all_pass"])

    def test_adversarial_witness_leaves_root_set(self):
        perm, witness = induced_perm(G_BAD)
        self.assertIsNone(perm)
        root, image = witness
        self.assertIn(root, set(ROOTS))
        self.assertNotIn(image, set(ROOTS))
        # the broken family is the even-parity (+-1)^8 family
        self.assertTrue(all(abs(x) == 1 for x in root))

    def test_group_closure(self):
        keys = set(ELEMENTS)
        for e in ELEMENTS:
            for f in ELEMENTS:
                self.assertIn(e2a.compose(e, f), keys)

    def test_every_element_is_lattice_linear_on_differences(self):
        rng = random.Random(7)
        for e in ELEMENTS:
            for _ in range(20):
                r, s = rng.choice(ROOTS), rng.choice(ROOTS)
                d = tuple(r[k] - s[k] for k in range(8))
                lhs = e2a.apply(e, d)
                rhs = tuple(e2a.apply(e, r)[k] - e2a.apply(e, s)[k]
                            for k in range(8))
                self.assertEqual(lhs, rhs)


class TestSchedules(unittest.TestCase):
    def test_coupled_inverse_depth2_exhaustive(self):
        bad = 0
        for a0 in range(240):
            p0, p0i = PERMS[a0 % 12], e2a.PINV[a0 % 12]
            for a1 in range(240):
                if p0i[p0[a1]] != a1:
                    bad += 1
        self.assertEqual(bad, 0)

    def test_maps_roundtrip_sampled(self):
        rng = random.Random(20261130)
        for _ in range(20_000):
            a = tuple(rng.randrange(240) for _ in range(3))
            self.assertEqual(coupled_inverse(coupled_map(a)), a)
            self.assertEqual(independent_inverse(independent_map(a)), a)

    def test_exact_points_agree_with_float_embedding(self):
        rng = random.Random(3)
        lam = e2a.LAM
        for _ in range(500):
            a = tuple(rng.randrange(240) for _ in range(3))
            alpha, beta = exact_fixed(a)
            direct = tuple(
                (ROOTS[a[0]][k] + lam * ROOTS[a[1]][k]
                 + lam * lam * ROOTS[a[2]][k]) / math.sqrt(8)
                for k in range(8))
            got = float_point(alpha, beta)
            for x, y in zip(direct, got):
                self.assertAlmostEqual(x, y, places=12)

    def test_zero_distance_forces_trivial_difference_triple(self):
        # Regression for the census case-split bug (first run reported
        # min separation 0.0 from the all-zero difference triple, i.e.
        # an address compared to itself). A zero distance needs
        # A = d0 - d2 = 0 and B = d1 + 3*d2 = 0, i.e. d1 = -3*d2.
        # This test proves that forces d2 = 0 within the difference
        # set, so the filtered census cannot hide a real collision.
        diffs = {tuple(r[k] - s[k] for k in range(8))
                 for r in ROOTS for s in ROOTS}
        self.assertEqual(len(diffs), 9361)
        for d2 in diffs:
            neg3 = tuple(-3 * x for x in d2)
            if neg3 in diffs:
                self.assertEqual(d2, (0,) * 8)

    def test_coupled_and_independent_points_are_fixed_points(self):
        # By construction both schedules embed through the fixed frame;
        # the content is the digit maps, checked here exactly.
        rng = random.Random(11)
        for _ in range(1_000):
            a = tuple(rng.randrange(240) for _ in range(3))
            self.assertEqual(exact_coupled(a),
                             exact_fixed(coupled_map(a)))
            self.assertEqual(exact_independent(a),
                             exact_fixed(independent_map(a)))


if __name__ == "__main__":
    unittest.main()
