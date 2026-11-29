import unittest

from debugging import (
    reverse_string,
    is_palindrome,
    safe_divide,
    find_maximum,
    remove_duplicates,
    factorial,
    is_prime,
    binary_search
)


class TestDebugging(unittest.TestCase):

    def test_reverse_string(self):
        self.assertEqual(reverse_string("Python"), "nohtyP")
        self.assertEqual(reverse_string(""), "")

    def test_palindrome(self):
        self.assertTrue(is_palindrome("Madam"))
        self.assertTrue(is_palindrome("Never odd or even"))
        self.assertFalse(is_palindrome("Python"))

    def test_safe_divide(self):
        self.assertEqual(safe_divide(10, 2), 5)
        self.assertIsNone(safe_divide(10, 0))

    def test_find_maximum(self):
        self.assertEqual(find_maximum([1, 9, 3]), 9)
        self.assertEqual(find_maximum([-5, -2]), -2)
        self.assertIsNone(find_maximum([]))

    def test_remove_duplicates(self):
        self.assertEqual(
            remove_duplicates([3, 1, 3, 2]),
            [3, 1, 2]
        )
        self.assertEqual(remove_duplicates([]), [])

    def test_factorial(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)

        with self.assertRaises(ValueError):
            factorial(-1)

    def test_is_prime(self):
        self.assertTrue(is_prime(17))
        self.assertTrue(is_prime(2))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(9))

    def test_binary_search(self):
        numbers = [1, 3, 5, 7, 9]

        self.assertEqual(binary_search(numbers, 5), 2)
        self.assertEqual(binary_search(numbers, 9), 4)
        self.assertEqual(binary_search(numbers, 1), 0)
        self.assertEqual(binary_search(numbers, 10), -1)
        self.assertEqual(binary_search([], 5), -1)


if __name__ == "__main__":
    unittest.main()
