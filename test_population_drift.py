import unittest
from population_drift import drift


class DriftTests(unittest.TestCase):
    def test_same_distribution(self):
        r = drift([0, 1, 2], [2, 0, 1], [1])
        self.assertEqual(r["psi"], 0)
        self.assertEqual(r["ks_distance"], 0)

    def test_disjoint(self):
        r = drift([0, 0], [2, 2], [1])
        self.assertGreater(r["psi"], 0)
        self.assertEqual(r["ks_distance"], 1)

    def test_symmetric(self):
        a = drift([0, 4], [1, 2, 3], [2])
        b = drift([1, 2, 3], [0, 4], [2])
        self.assertAlmostEqual(a["psi"], b["psi"])
        self.assertAlmostEqual(a["ks_distance"], b["ks_distance"])

    def test_boundaries(self):
        r = drift([0, 1, 2], [0, 1, 2], [1, 2])
        self.assertEqual(r["reference_counts"], [1, 1, 1])

    def test_invalid(self):
        for a, b, cuts in [([], [1], []), ([1], [float("nan")], []),
                           ([1], [2], [2, 1]), ([1], [2], [1, 1])]:
            with self.subTest(cuts=cuts), self.assertRaises(ValueError):
                drift(a, b, cuts)


if __name__ == "__main__":
    unittest.main()
