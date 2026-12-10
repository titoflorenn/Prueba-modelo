import unittest

from dispatch import plan_route


class DispatchTests(unittest.TestCase):
    def test_exact_capacity(self):
        self.assertEqual(plan_route([("A", 5)], 5), (["A"], []))

    def test_package_fills_remaining_capacity(self):
        self.assertEqual(plan_route([("A", 2), ("B", 3)], 5), (["A", "B"], []))

    def test_skips_oversize_and_loads_later_package(self):
        self.assertEqual(plan_route([("A", 7), ("B", 2)], 5), (["B"], ["A"]))

    def test_preserves_both_orders_and_capacity(self):
        packages = [("A", 2), ("B", 9), ("C", 2), ("D", 4), ("E", 1), ("F", 1)]
        original = packages.copy()
        self.assertEqual(plan_route(packages, 5), (["A", "C", "E"], ["B", "D", "F"]))
        self.assertEqual(packages, original)

    def test_zero_capacity(self):
        self.assertEqual(plan_route([("A", 1), ("B", 1)], 0), ([], ["A", "B"]))

    def test_empty_queue(self):
        self.assertEqual(plan_route([], 5), ([], []))


if __name__ == "__main__":
    unittest.main()
