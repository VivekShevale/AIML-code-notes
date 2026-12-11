"""
Topic: raise and Custom Exceptions
----------------------------------
raise : throw an exception yourself when something is invalid.
    raise ValueError("message")

Re-raise : inside except, a bare 'raise' throws the same exception again
           (e.g. log it, then let the caller handle it).
Chaining : raise NewError(...) from e   keeps the original cause in the traceback.

Custom exception: a class that inherits from Exception. Use it to give errors
meaningful, domain-specific names (InsufficientBalanceError beats ValueError).
"""


# 1. raise a built-in exception
def set_age(age):
    if age < 0:
        raise ValueError(f"Age cannot be negative: {age}")
    return age


try:
    set_age(-5)
except ValueError as e:
    print("Error:", e)              # Error: Age cannot be negative: -5


# 2. raise TypeError for a wrong type
def square(n):
    if not isinstance(n, (int, float)):
        raise TypeError("square() needs a number")
    return n * n


try:
    square("4")
except TypeError as e:
    print("Error:", e)              # Error: square() needs a number


# 3. Re-raising: handle partly, then pass it up
def parse_marks(text):
    try:
        return int(text)
    except ValueError:
        print("  log: could not parse", repr(text))
        raise                       # same exception goes to the caller


try:
    parse_marks("ninety")
except ValueError as e:
    print("Caller got:", e)
# log: could not parse 'ninety'
# Caller got: invalid literal for int() with base 10: 'ninety'


# 4. Exception chaining with 'from'
class ConfigError(Exception):
    pass


def load_port(settings):
    try:
        return int(settings["port"])
    except (KeyError, ValueError) as e:
        raise ConfigError("Invalid 'port' setting") from e


try:
    load_port({"host": "localhost"})
except ConfigError as e:
    print(e, "| caused by:", repr(e.__cause__))   # Invalid 'port' setting | caused by: KeyError('port')


# 5. Custom exceptions: a realistic bank example
class BankError(Exception):
    """Base class for all bank errors (lets callers catch them together)."""


class InsufficientBalanceError(BankError):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw Rs {amount}; balance is only Rs {balance}")


class InvalidAmountError(BankError):
    pass


class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance -= amount


acc = Account("Ram", 1000)

for action, amount in [("withdraw", 300), ("withdraw", 5000), ("deposit", -50)]:
    try:
        getattr(acc, action)(amount)
    except InsufficientBalanceError as e:
        print("Declined:", e, f"(short by Rs {e.amount - e.balance})")
    except BankError as e:                  # catches any other bank error
        print("Bank error:", type(e).__name__, "-", e)
    else:
        print(f"{action} Rs {amount} OK, balance = Rs {acc.balance}")
# withdraw Rs 300 OK, balance = Rs 700
# Declined: Cannot withdraw Rs 5000; balance is only Rs 700 (short by Rs 4300)
# Bank error: InvalidAmountError - Deposit amount must be positive

# 6. assert: a quick check for things that should never happen (debugging aid)
balance = acc.balance
assert balance >= 0, "Balance should never be negative"
print("assert passed, balance =", balance)  # assert passed, balance = 700
