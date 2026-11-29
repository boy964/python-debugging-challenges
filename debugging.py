"""
Python Debugging Challenges
Practice bug fixing, error handling,
algorithm optimization and edge cases.
"""


# Challenge 1: Reverse a string
def reverse_string(text):
    return text[::-1]


# Challenge 2: Check palindrome
def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]


# Challenge 3: Safe division
def safe_divide(a, b):
    if b == 0:
        return None
    return a / b


# Challenge 4: Find maximum number
def find_maximum(numbers):
    if not numbers:
        return None
    return max(numbers)


# Challenge 5: Remove duplicates
def remove_duplicates(numbers):
    return list(dict.fromkeys(numbers))


# Challenge 6: Calculate factorial
def factorial(n):
    if n < 0:
        raise ValueError("Negative number")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# Challenge 7: Check prime number
def is_prime(n):
    if n < 2:
        return False

    i = 2

    while i * i <= n:
        if n % i == 0:
            return False
        i += 1

    return True


# Challenge 8: Binary search
def binary_search(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


if __name__ == "__main__":
    print("PYTHON DEBUGGING CHALLENGES")
    print("-" * 35)

    print("Reverse:", reverse_string("Python"))
    print("Palindrome:", is_palindrome("madam"))
    print("Division:", safe_divide(10, 2))
    print("Maximum:", find_maximum([2, 8, 5]))
    print("Unique:", remove_duplicates([1, 2, 2, 3]))
    print("Factorial:", factorial(5))
    print("Prime:", is_prime(17))
    print("Search:", binary_search([1, 3, 5, 7], 5))
