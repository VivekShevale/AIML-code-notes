"""
Topic: Polymorphism, Operator Overloading and Dunder Methods
------------------------------------------------------------
Polymorphism = "many forms": the same method/operator behaves differently by object type.

1. Method overriding : child redefines a parent method.
2. Duck typing       : "if it walks like a duck..." Python cares only that the
                       object HAS the method, not what class it is.
3. Operator overloading: define dunder (double underscore) methods so +, ==, <,
                       len(), [] ... work with your own objects.

Note: Python has no method overloading by signature (the last def wins);
use default arguments or *args instead.
"""


# 1. Method overriding
class Shape:
    def area(self):
        return 0


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s ** 2


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return round(3.14 * self.r ** 2, 2)


for shape in [Square(4), Circle(2), Shape()]:
    print(type(shape).__name__, shape.area())
# Square 16
# Circle 12.56
# Shape 0


# 2. Duck typing: unrelated classes, same method name
class Duck:
    def speak(self):
        return "Quack"


class Robot:
    def speak(self):
        return "Beep"


def make_it_speak(thing):               # does not check the type
    print(thing.speak())


make_it_speak(Duck())                   # Quack
make_it_speak(Robot())                  # Beep

# Built-in polymorphism
print(len("abc"), len([1, 2]), len({"a": 1}))   # 3 2 1
print(1 + 2, "a" + "b", [1] + [2])              # 3 ab [1, 2]


# 3. Method "overloading" with default arguments
def add(a, b=0, c=0):
    return a + b + c


print(add(1), add(1, 2), add(1, 2, 3))  # 1 3 6


# 4. Operator overloading and dunder methods
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):                  # print(v), str(v): user-friendly
        return f"({self.x}, {self.y})"

    def __repr__(self):                 # repr(v), shell, inside lists: developer view
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):           # v1 + v2
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):           # v1 - v2
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):               # v * 3
        return Vector(self.x * k, self.y * k)

    def __eq__(self, other):            # v1 == v2
        return self.x == other.x and self.y == other.y

    def __lt__(self, other):            # v1 < v2 (compare by length) -> enables sorted()
        return self.length() < other.length()

    def length(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5


v1, v2 = Vector(2, 3), Vector(1, 1)
print(v1 + v2)                          # (3, 4)
print(v1 - v2)                          # (1, 2)
print(v1 * 3)                           # (6, 9)
print(v1 == Vector(2, 3))               # True
print(v2 < v1)                          # True
print([v1, v2])                         # [Vector(2, 3), Vector(1, 1)]   (uses __repr__)
print(sorted([v1, v2]))                 # [Vector(1, 1), Vector(2, 3)]   (uses __lt__)


# 5. Container dunders: __len__, __getitem__, __contains__
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):                  # len(p)
        return len(self.songs)

    def __getitem__(self, index):       # p[0], p[1:3], and makes it iterable
        return self.songs[index]

    def __contains__(self, song):       # "x" in p
        return song in self.songs


p = Playlist(["Song A", "Song B", "Song C"])
print(len(p))                           # 3
print(p[0], p[-1])                      # Song A Song C
print(p[1:])                            # ['Song B', 'Song C']
print("Song B" in p)                    # True
for song in p:
    print(song, end=" | ")              # Song A | Song B | Song C |
print()
