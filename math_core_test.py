import unittest
from math_core import sum, multiply


class TestMathCore(unittest.TestCase):

    def test_sum_positive_numbers(self):
        """Tests the sum function with two positive integers."""
        self.assertEqual(sum(5, 3), 8)

    def test_sum_negative_numbers(self):
        """Tests the sum function with two negative integers."""
        self.assertEqual(sum(-5, -3), -8)

    def test_sum_positive_and_negative(self):
        """Tests the sum function with a positive and a negative integer."""
        self.assertEqual(sum(5, -3), 2)
        self.assertEqual(sum(-5, 3), -2)

    def test_sum_with_zero(self):
        """Tests the sum function with zero."""
        self.assertEqual(sum(5, 0), 5)
        self.assertEqual(sum(0, 3), 3)
        self.assertEqual(sum(0, 0), 0)
        self.assertEqual(sum(-5, 0), -5)
        self.assertEqual(sum(0, -3), -3)

    def test_multiply_positive_numbers(self):
        """Tests the multiply function with two positive integers."""
        self.assertEqual(multiply(5, 3), 15)

    def test_multiply_negative_numbers(self):
        """Tests the multiply function with two negative integers."""
        self.assertEqual(multiply(-5, -3), 15)

    def test_multiply_positive_and_negative(self):
        """Tests the multiply function with a positive and a negative integer."""
        self.assertEqual(multiply(5, -3), -15)
        self.assertEqual(multiply(-5, 3), -15)

    def test_multiply_with_zero(self):
        """Tests the multiply function with zero."""
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 3), 0)
        self.assertEqual(multiply(0, 0), 0)
        self.assertEqual(multiply(-5, 0), 0)
        self.assertEqual(multiply(0, -3), 0)

    def test_multiply_by_one(self):
        """Tests the multiply function by one."""
        self.assertEqual(multiply(5, 1), 5)
        self.assertEqual(multiply(1, 3), 3)
        self.assertEqual(multiply(-5, 1), -5)
        self.assertEqual(multiply(1, -3), -3)


if __name__ == "__main__":
    unittest.main()
