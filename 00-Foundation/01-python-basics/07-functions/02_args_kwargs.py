"""
Topic: *args and **kwargs
-------------------------
Accept ANY number of arguments.

- *args    : collects extra POSITIONAL arguments into a tuple
- **kwargs : collects extra KEYWORD arguments into a dict

The names args/kwargs are a convention; the * and ** are what matter.
Order in a definition: normal, default, *args, keyword-only, **kwargs
"""


# 1. *args: any number of positional arguments
def total(*args):
    print(type(args), args)
    return sum(args)


print(total(1, 2))                      # <class 'tuple'> (1, 2)  -> 3
print(total(1, 2, 3, 4, 5))             # 15
print(total())                          # 0


# 2. Normal parameter + *args
def greet(greeting, *names):
    for name in names:
        print(f"{greeting}, {name}!")


greet("Hello", "Amit", "Riya")
# Hello, Amit!
# Hello, Riya!


# 3. **kwargs: any number of keyword arguments
def profile(**kwargs):
    print(type(kwargs))                 # <class 'dict'>
    for key, value in kwargs.items():
        print(f"{key} = {value}")


profile(name="Ramesh", age=21, city="Ahmedabad")
# name = Ramesh
# age = 21
# city = Ahmedabad


# 4. All together
def order(item, qty=1, *extras, express=False, **details):
    print(item, qty, extras, express, details)


order("Pizza", 2, "cheese", "olives", express=True, address="Pune", tip=50)
# Pizza 2 ('cheese', 'olives') True {'address': 'Pune', 'tip': 50}


# 5. Keyword-only arguments: parameters after *args (or a bare *) must be passed by name
def connect(host, *, port=5432, timeout=10):
    print(f"{host}:{port} (timeout {timeout}s)")


connect("localhost", port=8000)         # localhost:8000 (timeout 10s)
# connect("localhost", 8000)            # TypeError: takes 1 positional argument


# 6. Unpacking when CALLING: * spreads a list, ** spreads a dict
def add3(a, b, c):
    return a + b + c


nums = [1, 2, 3]
print(add3(*nums))                      # 6

values = {"a": 10, "b": 20, "c": 30}
print(add3(**values))                   # 60


# 7. Practical: a wrapper that forwards everything to another function
def log_call(func, *args, **kwargs):
    print(f"Calling {func.__name__} with {args} {kwargs}")
    return func(*args, **kwargs)


print(log_call(add3, 1, 2, c=3))
# Calling add3 with (1, 2) {'c': 3}
# 6
