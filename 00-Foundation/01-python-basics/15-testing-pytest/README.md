# 15. Testing with pytest

A **test** is code that checks your code automatically. Write it once, run it after every
change, and you instantly know if something broke. `pytest` is the most popular Python
testing framework: plain `assert`, clear failure messages, powerful fixtures.

## 📌 Topics Covered
- Why test, `pytest` conventions and how to run tests
- Writing tests with `assert`, `pytest.approx` for floats
- Testing exceptions with `pytest.raises`
- `@pytest.mark.parametrize`: one test, many inputs
- Fixtures: setup/teardown, `yield` fixtures, `conftest.py`, built-in `tmp_path`
- Markers: `skip`, `skipif`, `xfail`, custom markers
- Mocking with `monkeypatch` (fake an API call, env variables)

## Files
| File | Covers |
|---|---|
| [calculator.py](calculator.py) | Code under test (functions) |
| [bank_account.py](bank_account.py) | Code under test (class + custom exception) |
| [weather.py](weather.py) | Code under test that calls an external API |
| [conftest.py](conftest.py) | Shared fixtures, available to every test file |
| [pytest.ini](pytest.ini) | pytest settings + custom marker registration |
| [test_01_basics.py](test_01_basics.py) | `assert`, `approx`, `pytest.raises` |
| [test_02_parametrize.py](test_02_parametrize.py) | Many inputs with one test |
| [test_03_fixtures.py](test_03_fixtures.py) | Fixtures, teardown, `tmp_path` |
| [test_04_markers.py](test_04_markers.py) | `skip`, `skipif`, `xfail`, custom markers |
| [test_05_mocking.py](test_05_mocking.py) | `monkeypatch` to fake APIs and env vars |

## How to Run
```sh
pip install -r requirements.txt     # installs pytest

cd 15-testing-pytest
pytest                              # run all tests
pytest -v                           # verbose: one line per test
pytest test_01_basics.py            # one file
pytest test_01_basics.py::test_add  # one test
pytest -k "divide"                  # tests whose name contains "divide"
pytest -m "not slow"                # skip tests marked slow
pytest -x                           # stop at first failure
pytest -rs                          # show reasons for skipped tests
```

## Naming Conventions (pytest finds tests automatically)
| Item | Rule |
|---|---|
| Test file | `test_*.py` or `*_test.py` |
| Test function | starts with `test_` |
| Test class | starts with `Test`, no `__init__` |

## Reading the Output
| Symbol | Meaning |
|---|---|
| `.` / `PASSED` | Test passed |
| `F` / `FAILED` | An `assert` failed |
| `E` / `ERROR` | Error in setup/fixture |
| `s` / `SKIPPED` | Skipped on purpose |
| `x` / `XFAIL` | Expected to fail, and it did |

## A Good Test (Arrange, Act, Assert)
```python
def test_withdraw_reduces_balance():
    account = BankAccount("Rajesh", 1000)   # Arrange: set up
    account.withdraw(300)                   # Act: do the thing
    assert account.balance == 700           # Assert: check the result
```
