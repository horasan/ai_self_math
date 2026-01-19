import unittest
from math_core import sum_numbers, multiply_numbers


class TestMathCore(unittest.TestCase):
    """
    Unit tests for the math_core module.
    """

    def test_sum_numbers_positive(self):
        """
        Test sum_numbers with positive integers.
        """
        self.assertEqual(sum_numbers(5, 3), 8)
        self.assertEqual(sum_numbers(100, 200), 300)

    def test_sum_numbers_negative(self):
        """
        Test sum_numbers with negative integers.
        """
        self.assertEqual(sum_numbers(-5, -3), -8)
        self.assertEqual(sum_numbers(-100, -200), -300)

    def test_sum_numbers_mixed_signs(self):
        """
        Test sum_numbers with a mix of positive and negative integers.
        """
        self.assertEqual(sum_numbers(5, -3), 2)
        self.assertEqual(sum_numbers(-5, 3), -2)
        self.assertEqual(sum_numbers(10, -10), 0)

    def test_sum_numbers_zero(self):
        """
        Test sum_numbers with zero.
        """
        self.assertEqual(sum_numbers(0, 5), 5)
        self.assertEqual(sum_numbers(5, 0), 5)
        self.assertEqual(sum_numbers(0, 0), 0)
        self.assertEqual(sum_numbers(-5, 0), -5)
        self.assertEqual(sum_numbers(0, -5), -5)

    def test_multiply_numbers_positive(self):
        """
        Test multiply_numbers with positive integers.
        """
        self.assertEqual(multiply_numbers(5, 3), 15)
        self.assertEqual(multiply_numbers(10, 20), 200)

    def test_multiply_numbers_negative(self):
        """
        Test multiply_numbers with negative integers.
        """
        self.assertEqual(multiply_numbers(-5, -3), 15)
        self.assertEqual(multiply_numbers(-10, -20), 200)

    def test_multiply_numbers_mixed_signs(self):
        """
        Test multiply_numbers with a mix of positive and negative integers.
        """
        self.assertEqual(multiply_numbers(5, -3), -15)
        self.assertEqual(multiply_numbers(-5, 3), -15)

    def test_multiply_numbers_zero(self):
        """
        Test multiply_numbers with zero.
        """
        self.assertEqual(multiply_numbers(0, 5), 0)
        self.assertEqual(multiply_numbers(5, 0), 0)
        self.assertEqual(multiply_numbers(0, 0), 0)
        self.assertEqual(multiply_numbers(-5, 0), 0)
        self.assertEqual(multiply_numbers(0, -5), 0)

    def test_multiply_numbers_one(self):
        """
        Test multiply_numbers with one.
        """
        self.assertEqual(multiply_numbers(1, 5), 5)
        self.assertEqual(multiply_numbers(5, 1), 5)
        self.assertEqual(multiply_numbers(-5, 1), -5)
        self.assertEqual(multiply_numbers(1, -5), -5)
        self.assertEqual(multiply_numbers(1, 1), 1)
        self.assertEqual(multiply_numbers(-1, -1), 1)
        self.assertEqual(multiply_numbers(-1, 5), -5)
        self.assertEqual(multiply_numbers(5, -1), -5)


if __name__ == "__main__":
    unittest.main()
