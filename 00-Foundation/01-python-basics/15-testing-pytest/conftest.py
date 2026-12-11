"""
conftest.py: fixtures defined here are available to EVERY test file in this folder
automatically (no import needed). pytest loads it before running tests.
"""

import pytest

from bank_account import BankAccount


@pytest.fixture
def account():
    """A fresh account with 1000 for each test that asks for it."""
    return BankAccount("Rajesh", 1000)
