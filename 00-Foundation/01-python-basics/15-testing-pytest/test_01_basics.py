"""
Topic: pytest Basics
--------------------
- A test is a function whose name starts with test_.
- Use a plain `assert`: if it's False, the test fails and pytest shows both values.
- Floats: use pytest.approx because 0.1 + 0.2 != 0.3 exactly.
- Exceptions: `with pytest.raises(ErrorType, match="regex"):` passes only if that error is raised.

Run:  pytest test_01_basics.py -v
"""

import pytest

from calculator import add, divide, is_even


# 1. Simple asserts
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add("a", "b") == "ab"


def test_is_even():
    assert is_even(4)
    assert not is_even(7)


# 2. Comparing floats
def test_float_addition():
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_divide():
    assert divide(10, 4) == 2.5
    assert divide(1, 3) == pytest.approx(0.333, abs=1e-3)


# 3. Testing that an exception is raised
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


def test_divide_by_zero_message():
    with pytest.raises(ZeroDivisionError, match="cannot divide"):
        divide(5, 0)


def test_is_even_rejects_float():
    with pytest.raises(TypeError) as exc_info:
        is_even(2.5)
    assert "integer" in str(exc_info.value)


# 4. Grouping related tests in a class (no __init__)
class TestCollections:
    def test_list_contains(self):
        assert 3 in [1, 2, 3]

    def test_dict_equality(self):
        assert {"a": 1, "b": 2} == {"b": 2, "a": 1}
