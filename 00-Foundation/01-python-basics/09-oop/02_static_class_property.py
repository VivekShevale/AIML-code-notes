"""
Topic: Static Methods, Class Methods and @property
--------------------------------------------------
- Instance method : def m(self)          -> works with object data
- Class method    : @classmethod def m(cls)  -> works with class data; used as
                    "alternative constructors" (from_string, from_dict...)
- Static method   : @staticmethod def m()    -> plain utility function placed
                    inside the class; no self, no cls
- @property       : call a method like an attribute (obj.area instead of obj.area());
                    with @x.setter you can validate values on assignment.
"""


class Employee:
    raise_percent = 10              # class attribute

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # 1. Instance method
    def apply_raise(self):
        self.salary += self.salary * Employee.raise_percent / 100

    # 2. Class method: changes class-level data
    @classmethod
    def set_raise(cls, percent):
        cls.raise_percent = percent

    # 3. Class method as an alternative constructor
    @classmethod
    def from_string(cls, text):
        name, salary = text.split("-")
        return cls(name, int(salary))

    # 4. Static method: related utility, needs no object or class data
    @staticmethod
    def is_workday(day):
        return day.lower() not in ("saturday", "sunday")


e1 = Employee("Suresh", 50000)
e1.apply_raise()
print(e1.salary)                            # 55000.0

Employee.set_raise(20)
print(Employee.raise_percent)               # 20

e2 = Employee.from_string("Amit-40000")
print(e2.name, e2.salary)                   # Amit 40000

print(Employee.is_workday("Sunday"))        # False
print(e1.is_workday("Monday"))              # True (can call via object too)


# 5. @property: getter, setter, deleter
class Circle:
    def __init__(self, radius):
        self.radius = radius                # goes through the setter below

    @property
    def radius(self):                       # getter
        return self._radius

    @radius.setter
    def radius(self, value):                # setter with validation
        if value <= 0:
            raise ValueError("Radius must be positive")
        self._radius = value

    @radius.deleter
    def radius(self):
        print("Deleting radius")
        del self._radius

    @property
    def area(self):                         # read-only computed attribute
        return round(3.14159 * self._radius ** 2, 2)


c = Circle(5)
print(c.radius, c.area)                     # 5 78.54  (no parentheses)
c.radius = 10                               # calls the setter
print(c.area)                               # 314.16

try:
    c.radius = -3
except ValueError as e:
    print("Error:", e)                      # Error: Radius must be positive

try:
    c.area = 50                             # no setter -> read-only
except AttributeError as e:
    print("Error:", e)                      # Error: property 'area' of 'Circle' object has no setter

del c.radius                                # Deleting radius
