"""
Python Debugging Challenges - Buggy Examples

These functions intentionally contain bugs.
Corrected solutions are available in debugging.py.
"""


# Bug 1: Incorrect string reversal
def reverse_string(text):
    return text[::1]


# Bug 2: Case-sensitive palindrome
def is_palindrome(text):
    return text == text[::-1]


# Bug 3: Missing zero division handling
def safe_divide(a, b):
    return a / b


# Bug 4: Missing empty list handling
def find_maximum(numbers):
    return max(numbers)


# Bug 5: Duplicate removal loses order
def remove_duplicates(numbers):
    return list(set(numbers))


# Bug 6: Incorrect factorial initialization
def factorial(n):
    result = 0

    for i in range(1, n + 1):
        result *= i

    return result


# Bug 7: Incorrect prime number logic
def is_prime(n):
    for i in range(2, n):
        if n % i == 0:
            return False

    return True


# Bug 8: Incorrect binary search boundary
def binary_search(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:
        mid = (left + right) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
