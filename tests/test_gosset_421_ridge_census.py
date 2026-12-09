import unittest
from experiments.gosset_421_ridge_census import census


class Gosset421RidgeCensus(unittest.TestCase):
    def test_constants_match_lean_basic(self):
        r = census()
        self.assertEqual(r["simplex_cells"], 17280)
        self.assertEqual(r["orthoplex_cells"], 2160)
        self.assertEqual(r["ridges"], 207360)
        self.assertEqual(r["roots_per_orthoplex"], [14])
        self.assertEqual(r["ridge_types_(simplex_cells,orthoplex_cells):count"],
                         {"(0, 2)": 69120, "(1, 1)": 138240})


if __name__ == "__main__":
    unittest.main()
