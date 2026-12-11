"""
Topic: Function Basics
----------------------
A function is a named, reusable block of code. Write it once, call it many times.

    def function_name(parameters):
        '''docstring'''
        ...
        return value

- Parameter = variable in the definition. Argument = actual value passed in the call.
- return sends a value back; without return, the function returns None.
- Default arguments give a parameter a fallback value.
- Keyword arguments pass values by NAME, so order doesn't matter.
"""


# 1. Function without parameters
def greet():
    print("Hello!")


greet()                                 # Hello!


# 2. Function with parameters
def greet_user(name):
    print(f"Hello, {name}!")


greet_user("Ramesh")                     # Hello, Ramesh!


# 3. Function with a return value
def add(a, b):
    return a + b


result = add(3, 4)
print(result)                           # 7
print(add(10, 20) * 2)                  # 60


# 4. No return statement -> returns None
def say_hi():
    print("Hi")


value = say_hi()                        # Hi
print(value)                            # None


# 5. Returning several values (packed into a tuple)
def calc(a, b):
    return a + b, a - b, a * b


s, d, p = calc(8, 2)
print(s, d, p)                          # 10 6 16


# 6. Default arguments
def power(base, exp=2):
    return base ** exp


print(power(5))                         # 25  (exp uses the default 2)
print(power(2, 5))                      # 32


# 7. Keyword arguments: order doesn't matter
def student_info(name, age, city):
    print(f"{name}, {age}, {city}")


student_info("Amit", 20, "Pune")                    # positional
student_info(city="Delhi", name="Riya", age=21)     # keyword
student_info("Karan", city="Surat", age=19)         # mixed: positional first


# 8. Default-argument trap: never use a mutable default like []
def add_item(item, bucket=None):
    if bucket is None:                  # create a new list on every call
        bucket = []
    bucket.append(item)
    return bucket


print(add_item("a"))                    # ['a']
print(add_item("b"))                    # ['b']  (not ['a', 'b'])


# 9. Docstring and help
def area_circle(r):
    """Return the area of a circle with radius r."""
    return 3.14159 * r * r


print(area_circle(2))                   # 12.56636
print(area_circle.__doc__)              # Return the area of a circle with radius r.


# 10. Functions are objects: they can be assigned and passed around
def shout(text):
    return text.upper()


def apply(func, value):
    return func(value)


print(apply(shout, "hello"))            # HELLO
