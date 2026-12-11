"""
Topic: Parametrize
------------------
@pytest.mark.parametrize runs the SAME test with MANY inputs.
Each input set shows up as a separate test in the report, e.g. test_grade[80-Distinction].

    @pytest.mark.parametrize("arg1, arg2", [(v1, v2), (v3, v4)])
    def test_x(arg1, arg2): ...

Run:  pytest test_02_parametrize.py -v
"""

import pytest

from calculator import add, grade, is_even


# 1. One parameter
@pytest.mark.parametrize("n", [0, 2, 4, 100, -6])
def test_even_numbers(n):
    assert is_even(n)


# 2. Several parameters: input(s) + expected output
@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-5, 5, 0),
    (2.5, 2.5, 5.0),
])
def test_add(a, b, expected):
    assert add(a, b) == expected


# 3. Boundary values: the most important cases to test
@pytest.mark.parametrize("marks, expected", [
    (100, "Distinction"),
    (75, "Distinction"),
    (74, "First"),
    (60, "First"),
    (40, "Pass"),
    (39, "Fail"),
    (0, "Fail"),
])
def test_grade(marks, expected):
    assert grade(marks) == expected


# 4. Parametrize invalid inputs with exceptions, and give readable test ids
@pytest.mark.parametrize("marks", [-1, 101, 500], ids=["negative", "just-above", "way-above"])
def test_grade_invalid(marks):
    with pytest.raises(ValueError, match="0-100"):
        grade(marks)


# 5. Stacking parametrize = every combination (2 x 3 = 6 tests)
@pytest.mark.parametrize("x", [1, 2])
@pytest.mark.parametrize("y", [10, 20, 30])
def test_add_is_commutative(x, y):
    assert add(x, y) == add(y, x)
