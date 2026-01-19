import unittest
from math_core import sum, multiply


class TestMathCore(unittest.TestCase):
    """Unit tests for the math_core module."""

    def test_sum_positive_numbers(self):
        """Tests the sum function with positive integers."""
        self.assertEqual(sum(5, 3), 8)
        self.assertEqual(sum(100, 200), 300)

    def test_sum_negative_numbers(self):
        """Tests the sum function with negative integers."""
        self.assertEqual(sum(-5, -3), -8)
        self.assertEqual(sum(-100, -200), -300)

    def test_sum_positive_and_negative_numbers(self):
        """Tests the sum function with a mix of positive and negative integers."""
        self.assertEqual(sum(5, -3), 2)
        self.assertEqual(sum(-5, 3), -2)
        self.assertEqual(sum(10, -10), 0)

    def test_sum_with_zero(self):
        """Tests the sum function with zero."""
        self.assertEqual(sum(5, 0), 5)
        self.assertEqual(sum(0, 5), 5)
        self.assertEqual(sum(0, 0), 0)
        self.assertEqual(sum(-5, 0), -5)
        self.assertEqual(sum(0, -5), -5)

    def test_multiply_positive_numbers(self):
        """Tests the multiply function with positive integers."""
        self.assertEqual(multiply(5, 3), 15)
        self.assertEqual(multiply(100, 200), 20000)

    def test_multiply_negative_numbers(self):
        """Tests the multiply function with negative integers."""
        self.assertEqual(multiply(-5, -3), 15)
        self.assertEqual(multiply(-100, -200), 20000)

    def test_multiply_positive_and_negative_numbers(self):
        """Tests the multiply function with a mix of positive and negative integers."""
        self.assertEqual(multiply(5, -3), -15)
        self.assertEqual(multiply(-5, 3), -15)

    def test_multiply_with_zero(self):
        """Tests the multiply function with zero."""
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(multiply(0, 0), 0)
        self.assertEqual(multiply(-5, 0), 0)
        self.assertEqual(multiply(0, -5), 0)

    def test_multiply_large_numbers(self):
        """Tests the multiply function with large integers."""
        self.assertEqual(multiply(1000000, 1000000), 1000000000000)
        self.assertEqual(multiply(-1000000, 1000000), -1000000000000)


if __name__ == "__main__":
    unittest.main()
