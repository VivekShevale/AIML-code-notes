"""
Topic: Abstraction
------------------
Abstraction = show only WHAT an object does (its interface) and hide HOW it does it.
Example: you call car.start() without knowing the engine internals.

Why?
- Users depend on a simple interface, not on implementation details
- Forces every subclass to provide the required methods (a contract)
- Implementations can be swapped (e.g. OpenAI model vs local model) without changing callers

How (module abc):
    from abc import ABC, abstractmethod

    class Base(ABC):                 # abstract class
        @abstractmethod
        def method(self): ...        # no implementation here

- An abstract class CANNOT be instantiated.
- A child must implement ALL abstract methods, otherwise it is abstract too.
- Abstract classes may also contain normal (concrete) methods.
"""

from abc import ABC, abstractmethod


# 1. Abstract class: defines the interface
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

    def describe(self):                 # concrete method, shared by all children
        print(f"{type(self).__name__}: area={self.area()}, perimeter={self.perimeter()}")


# 2. Concrete classes: provide the implementation
class Rectangle(Shape):
    def __init__(self, l, w):
        self.l, self.w = l, w

    def area(self):
        return self.l * self.w

    def perimeter(self):
        return 2 * (self.l + self.w)


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return round(3.14 * self.r ** 2, 2)

    def perimeter(self):
        return round(2 * 3.14 * self.r, 2)


# 3. Callers only use the interface
for s in [Rectangle(4, 5), Circle(2)]:
    s.describe()
# Rectangle: area=20, perimeter=18
# Circle: area=12.56, perimeter=12.56

# 4. Cannot instantiate an abstract class
try:
    Shape()
except TypeError as e:
    print("Error:", e)                  # Error: Can't instantiate abstract class Shape ...


# 5. Partial implementation error: child forgot perimeter()
class Triangle(Shape):
    def area(self):
        return 0


try:
    Triangle()
except TypeError as e:
    print("Error:", e)                  # Error: Can't instantiate abstract class Triangle ... 'perimeter'


# 6. Real-world style: swap implementations behind one interface
class LLMClient(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str: ...


class FakeCloudModel(LLMClient):
    def generate(self, prompt):
        return f"[cloud] answer to: {prompt}"


class FakeLocalModel(LLMClient):
    def generate(self, prompt):
        return f"[local] answer to: {prompt}"


def ask(client: LLMClient, question):   # works with ANY LLMClient
    print(client.generate(question))


ask(FakeCloudModel(), "What is Python?")    # [cloud] answer to: What is Python?
ask(FakeLocalModel(), "What is Python?")    # [local] answer to: What is Python?
