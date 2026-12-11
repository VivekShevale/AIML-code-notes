"""
Topic: Iterators vs Iterables
-----------------------------
Iterable: an object you can loop over. It has __iter__() which returns an iterator.
          Examples: list, tuple, str, dict, set, range, file.
Iterator: an object that produces items ONE AT A TIME with __next__(),
          remembers its position, and raises StopIteration when finished.
          An iterator is also iterable (its __iter__ returns itself).

How a for loop really works:
    it = iter(iterable)          # get an iterator
    while True:
        try:
            item = next(it)      # get next item
        except StopIteration:
            break                # loop ends

| Iterable                 | Iterator                         |
|--------------------------|----------------------------------|
| Can be looped many times | Can be consumed only ONCE        |
| Has __iter__             | Has __iter__ AND __next__        |
| list, str, dict, range   | iter(list), file, generator, map |
"""

# 1. iter() and next()
nums = [10, 20, 30]                 # iterable
it = iter(nums)                     # iterator
print(next(it))                     # 10
print(next(it))                     # 20
print(next(it))                     # 30
try:
    next(it)
except StopIteration:
    print("StopIteration: no more items")

# 2. A for loop written manually
it = iter("abc")
while True:
    try:
        print(next(it), end=" ")    # a b c
    except StopIteration:
        break
print()

# 3. An iterator is consumed only once; an iterable can be reused
squares = map(lambda x: x * x, [1, 2, 3])   # map returns an iterator
print(list(squares))                # [1, 4, 9]
print(list(squares))                # []   (already used up!)
print(list(nums), list(nums))       # [10, 20, 30] [10, 20, 30]  (list can be reused)

# 4. Checking types
from collections.abc import Iterable, Iterator
print(isinstance(nums, Iterable), isinstance(nums, Iterator))          # True False
print(isinstance(iter(nums), Iterable), isinstance(iter(nums), Iterator))  # True True

# 5. next() with a default avoids StopIteration
it = iter([1])
print(next(it, "done"), next(it, "done"))   # 1 done


# 6. Custom iterator class: countdown
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for n in Countdown(3):
    print(n, end=" ")               # 3 2 1
print()

# 7. Easier way: a generator function creates an iterator for you (see section 12)
def countdown(start):
    while start > 0:
        yield start
        start -= 1


print(list(countdown(3)))           # [3, 2, 1]
