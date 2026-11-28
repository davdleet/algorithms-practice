import unittest

from jarvis_selftest.clamp import clamp


class ClampTest(unittest.TestCase):
    def test_inside_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_below_range(self):
        self.assertEqual(clamp(-3, 0, 10), 0)

    def test_above_range(self):
        self.assertEqual(clamp(42, 0, 10), 10)

    def test_equal_to_lower_bound(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_equal_to_upper_bound(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_lo_equals_hi(self):
        self.assertEqual(clamp(-1, 7, 7), 7)
        self.assertEqual(clamp(7, 7, 7), 7)
        self.assertEqual(clamp(9, 7, 7), 7)

    def test_lo_greater_than_hi_raises(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)


if __name__ == "__main__":
    unittest.main()
