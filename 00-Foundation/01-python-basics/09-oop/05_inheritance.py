"""
Topic: Inheritance and super()
------------------------------
Inheritance lets a child class reuse (and extend/override) a parent class.

    class Child(Parent): ...

| Type       | Shape                      |
|------------|----------------------------|
| Single     | A -> B                     |
| Multilevel | A -> B -> C                |
| Multiple   | A, B -> C                  |
| Hierarchical | A -> B, A -> C           |

super() = call the parent's version of a method (mostly __init__).
MRO (Method Resolution Order) = the order Python searches classes for a method.
See it with ClassName.mro() or ClassName.__mro__.
"""


# 1. Single inheritance
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sound(self):
        print("Some sound")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)          # reuse parent constructor
        self.breed = breed

    def sound(self):                    # override
        print(f"{self.name} says Woof")


d = Dog("Tommy", "Labrador")
d.eat()                                 # Tommy is eating   (inherited)
d.sound()                               # Tommy says Woof   (overridden)
print(d.breed)                          # Labrador
print(isinstance(d, Animal), issubclass(Dog, Animal))   # True True


# 2. Multilevel inheritance: Person -> Employee -> Manager
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Name: {self.name}"


class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def info(self):
        return super().info() + f", Salary: {self.salary}"     # extend parent method


class Manager(Employee):
    def __init__(self, name, salary, team):
        super().__init__(name, salary)
        self.team = team

    def info(self):
        return super().info() + f", Team: {self.team}"


m = Manager("Suresh", 90000, "AI")
print(m.info())                         # Name: Suresh, Salary: 90000, Team: AI


# 3. Multiple inheritance
class Camera:
    def click(self):
        print("Photo clicked")

    def power(self):
        print("Camera power")


class Phone:
    def call(self):
        print("Calling...")

    def power(self):
        print("Phone power")


class SmartPhone(Camera, Phone):        # left-to-right priority
    pass


sp = SmartPhone()
sp.click()                              # Photo clicked
sp.call()                               # Calling...
sp.power()                              # Camera power  (Camera comes first in MRO)
print([c.__name__ for c in SmartPhone.mro()])
# ['SmartPhone', 'Camera', 'Phone', 'object']


# 4. Diamond problem: super() follows the MRO, so each class runs once
class A:
    def hello(self):
        print("A")


class B(A):
    def hello(self):
        print("B")
        super().hello()


class C(A):
    def hello(self):
        print("C")
        super().hello()


class D(B, C):
    def hello(self):
        print("D")
        super().hello()


D().hello()                             # D B C A
print([c.__name__ for c in D.mro()])    # ['D', 'B', 'C', 'A', 'object']
