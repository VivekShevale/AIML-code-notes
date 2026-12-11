"""Code under test: a class with a custom exception."""


class InsufficientFundsError(Exception):
    pass


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(f"balance {self.balance} < {amount}")
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def save_statement(self, path):
        lines = [f"{kind},{amount}" for kind, amount in self.history]
        path.write_text("\n".join(lines))
