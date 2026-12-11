"""
Topic: Data Types
-----------------
Every value in Python has a type. Use type(value) to check it and
isinstance(value, type) to test it.

Mutable   (can change after creation): list, dict, set, bytearray
Immutable (cannot change):             int, float, complex, bool, str, tuple, frozenset, bytes, None
"""

# 1. Numeric types
i = 25                      # int: whole numbers, unlimited size
f = 3.14                    # float: decimal numbers
c = 2 + 3j                  # complex: real + imaginary
print(type(i), type(f), type(c))    # <class 'int'> <class 'float'> <class 'complex'>
print(c.real, c.imag)               # 2.0 3.0
print(2 ** 100)                     # 1267650600228229401496703205376 (no overflow)

# 2. String (text)
s = "Python"
print(type(s), len(s))              # <class 'str'> 6

# 3. Boolean (a subclass of int: True == 1, False == 0)
is_active = True
print(type(is_active), True + True) # <class 'bool'> 2

# 4. None: represents "no value"
result = None
print(type(result), result is None) # <class 'NoneType'> True

# 5. Sequence types: ordered, indexable
lst = [1, 2, 3]             # list: mutable
tup = (1, 2, 3)             # tuple: immutable
rng = range(1, 4)           # range: sequence of numbers, generated lazily
print(type(lst), type(tup), type(rng))
print(list(rng))                    # [1, 2, 3]

# 6. Mapping type: key -> value pairs
student = {"name": "Rajesh", "age": 21}
print(type(student), student["name"])   # <class 'dict'> Rajesh

# 7. Set types: unordered, unique items
st = {1, 2, 2, 3}           # set: mutable, duplicates removed
fs = frozenset([1, 2, 3])   # frozenset: immutable set
print(st, type(fs))                 # {1, 2, 3} <class 'frozenset'>

# 8. Binary types: raw bytes (files, images, network data)
b = b"hello"                        # bytes: immutable
ba = bytearray(b"hello")            # bytearray: mutable
mv = memoryview(b)                  # memoryview: view of the bytes without copying them
ba[0] = 72                          # 72 = ASCII 'H'
print(b, ba, mv[0])                 # b'hello' bytearray(b'Hello') 104

# 9. isinstance() is the recommended way to check a type
print(isinstance(i, int))           # True
print(isinstance(f, (int, float)))  # True: checks against several types
