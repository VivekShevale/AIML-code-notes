"""
Topic: Encapsulation
--------------------
Encapsulation = bundle data (attributes) and the methods that work on it inside
one class, and CONTROL access to that data from outside.

Why?
- Data hiding : outside code cannot directly break the object's internal state
- Validation  : every change goes through a method that can check the value
- Flexibility : internals can change without breaking code that uses the class

Python has no `private` keyword; it uses naming conventions:

| Name       | Meaning   | Access from outside                           |
|------------|-----------|-----------------------------------------------|
| balance    | public    | yes                                           |
| _balance   | protected | yes, but "internal, please don't" (convention)|
| __balance  | private   | name-mangled to _ClassName__balance           |
"""


# 1. public, _protected and __private attributes
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner              # public
        self._bank = "SBI"              # protected (convention only)
        self.__balance = balance        # private (name-mangled)

    # 2. Getter and setter-style methods: the ONLY way to touch __balance
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:                 # validation
            print("Invalid amount")
            return
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance")
            return
        self.__balance -= amount


acc = BankAccount("Suresh", 1000)
acc.deposit(500)
acc.deposit(-50)                        # Invalid amount
acc.withdraw(5000)                      # Insufficient balance
print(acc.get_balance())                # 1500

# 3. Public and protected are accessible
print(acc.owner, acc._bank)             # Suresh SBI

# 4. Private is not accessible by its name
try:
    print(acc.__balance)
except AttributeError as e:
    print("Error:", e)                  # Error: 'BankAccount' object has no attribute '__balance'

# 5. Name mangling: Python renames __balance to _BankAccount__balance
print(acc._BankAccount__balance)        # 1500 (possible, but never do this)
print([k for k in acc.__dict__])        # ['owner', '_bank', '_BankAccount__balance']

# Assigning acc.__balance from outside creates a NEW unrelated attribute
acc.__balance = 0
print(acc.get_balance())                # 1500 (real balance untouched)


# 6. Pythonic getters/setters with @property (see 02_static_class_property.py)
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks              # goes through the setter

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = value


s = Student("Amit", 75)
s.marks = 90                            # looks like normal assignment, but validated
print(s.marks)                          # 90
try:
    s.marks = 150
except ValueError as e:
    print("Error:", e)                  # Error: Marks must be between 0 and 100


# 7. Private methods: internal helpers hidden from users
class Order:
    def __init__(self, amount):
        self.amount = amount

    def __tax(self):                    # private helper
        return self.amount * 0.18

    def total(self):                    # public interface
        return self.amount + self.__tax()


print(Order(100).total())               # 118.0
