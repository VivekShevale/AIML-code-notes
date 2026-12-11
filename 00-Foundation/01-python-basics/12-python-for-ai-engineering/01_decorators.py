"""
Topic: Decorators
-----------------
A decorator is a function that takes a function, adds behaviour around it, and
returns a new function, WITHOUT changing the original code.

    @decorator              is the same as     func = decorator(func)
    def func(): ...

Works because functions are objects: they can be passed, returned and defined inside others.
Always use @functools.wraps(func) inside so the wrapped function keeps its name and docstring.
"""

import functools
import time


# 1. Functions are objects (the foundation of decorators)
def shout(text):
    return text.upper()


speak = shout                           # assign to another name
print(speak("hi"))                      # HI


def apply(func, value):                 # pass a function as an argument
    return func(value)


print(apply(len, "hello"))              # 5


# 2. Simple decorator
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):       # *args/**kwargs: works with any signature
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper


@log_call
def add(a, b):
    """Add two numbers."""
    return a + b


add(2, 3)
# Calling add(2, 3)
# add returned 5
print(add.__name__, "-", add.__doc__)   # add - Add two numbers.   (thanks to wraps)


# 3. Timing decorator (e.g. measure how long an LLM call takes)
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.3f}s")
        return result
    return wrapper


@timer
def slow_task():
    time.sleep(0.3)
    return "done"


print(slow_task())                      # slow_task took 0.300s / done


# 4. Decorator with arguments: needs one extra outer function
def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
            raise RuntimeError(f"{func.__name__} failed after {times} attempts")
        return wrapper
    return decorator


calls = {"n": 0}


@retry(times=3)
def flaky_api():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("server busy")
    return "success"


print(flaky_api())
# Attempt 1 failed: server busy
# Attempt 2 failed: server busy
# success


# 5. Stacking decorators: applied bottom-up (timer wraps log_call wraps multiply)
@timer
@log_call
def multiply(a, b):
    return a * b


multiply(4, 5)


# 6. Built-in decorators you will use often
@functools.lru_cache(maxsize=None)      # caches results: same input -> no recomputation
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(50))                          # 12586269025 (instant thanks to caching)
# Others: @staticmethod, @classmethod, @property, @dataclass (see 09-oop)
