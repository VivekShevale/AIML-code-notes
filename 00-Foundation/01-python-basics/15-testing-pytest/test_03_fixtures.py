"""
Topic: Fixtures
---------------
A fixture prepares data/resources a test needs. A test asks for a fixture simply by
using its NAME as a parameter, and pytest passes in the value.

- @pytest.fixture             define a fixture
- yield inside a fixture      code before yield = setup, code after = teardown (cleanup)
- scope="function" (default)  new value for every test; also "module", "session"
- conftest.py                 fixtures shared by all test files (`account` comes from there)
- Built-in fixtures           tmp_path (temporary folder), monkeypatch, capsys ...

Run:  pytest test_03_fixtures.py -v
"""

import pytest

from bank_account import BankAccount, InsufficientFundsError


# 1. A fixture defined in this file
@pytest.fixture
def empty_account():
    return BankAccount("Ramesh")


def test_new_account_is_empty(empty_account):
    assert empty_account.balance == 0
    assert empty_account.history == []


# 2. Using the shared `account` fixture from conftest.py
def test_deposit(account):
    account.deposit(500)
    assert account.balance == 1500


def test_withdraw(account):
    account.withdraw(300)
    assert account.balance == 700       # fresh account: the deposit above didn't affect this


def test_overdraw_raises(account):
    with pytest.raises(InsufficientFundsError):
        account.withdraw(5000)
    assert account.balance == 1000      # balance unchanged after a failed withdrawal


def test_invalid_deposit(account):
    with pytest.raises(ValueError):
        account.deposit(-10)


# 3. yield fixture: setup + teardown
log = []


@pytest.fixture
def db_connection():
    log.append("connect")               # setup
    yield {"connected": True}           # value given to the test
    log.append("disconnect")            # teardown: runs even if the test fails


def test_uses_connection(db_connection):
    assert db_connection["connected"]
    assert log[-1] == "connect"


def test_teardown_ran():
    assert log == ["connect", "disconnect"]


# 4. Fixtures can use other fixtures
@pytest.fixture
def rich_account(account):
    account.deposit(9000)
    return account


def test_rich_account(rich_account):
    assert rich_account.balance == 10_000


# 5. Built-in tmp_path: a fresh temporary folder (pathlib.Path), deleted automatically
def test_save_statement(account, tmp_path):
    account.deposit(200)
    account.withdraw(50)
    file = tmp_path / "statement.csv"
    account.save_statement(file)
    assert file.read_text() == "deposit,200\nwithdraw,50"


# 6. Built-in capsys: capture printed output
def test_print_output(capsys):
    print("Hello, Suresh")
    captured = capsys.readouterr()
    assert captured.out == "Hello, Suresh\n"
