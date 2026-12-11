"""math_utils: simple math helpers (a module inside mypackage)."""

PI = 3.14159


def add(*nums):
    return sum(nums)


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":              # quick self-test when run directly
    print(add(1, 2, 3), factorial(5), is_prime(7))   # 6 120 True
