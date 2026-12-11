"""Code under test: simple functions."""


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


def is_even(n):
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    return n % 2 == 0


def grade(marks):
    if not 0 <= marks <= 100:
        raise ValueError(f"marks must be 0-100, got {marks}")
    if marks >= 75:
        return "Distinction"
    if marks >= 60:
        return "First"
    if marks >= 40:
        return "Pass"
    return "Fail"
