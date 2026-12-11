"""
Topic: functools.wraps
----------------------
A decorator replaces your function with a WRAPPER function. Without care, the wrapper's
identity replaces the original's: __name__, __doc__, type hints and help() all show "wrapper".
That breaks debugging, logging, documentation tools and frameworks (FastAPI, pytest, Flask)
that read a function's name or signature.

Fix: decorate the wrapper with @wraps(func). It copies __name__, __qualname__, __doc__,
__module__, __annotations__ and __dict__ from func, and stores the original in __wrapped__.
"""

import time
from functools import wraps


# 1. The problem: decorator WITHOUT wraps
def timer_bad(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@timer_bad
def train_model(epochs: int) -> str:
    """Train the model for a number of epochs."""
    return f"trained {epochs} epochs"


print(train_model(3))                   # trained 3 epochs   (still works...)
print(train_model.__name__)             # wrapper            (...but identity is lost)
print(train_model.__doc__)              # None
print(train_model.__annotations__)      # {}


# 2. The fix: decorator WITH wraps
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"  {func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper


@timer
def evaluate(model: str) -> float:
    """Return the accuracy of a model."""
    time.sleep(0.05)
    return 0.92


print(evaluate("baseline"))
#   evaluate took 0.0501s   (e.g.)
# 0.92
print(evaluate.__name__)                # evaluate
print(evaluate.__doc__)                 # Return the accuracy of a model.
print(evaluate.__annotations__)         # {'model': <class 'str'>, 'return': <class 'float'>}

# 3. __wrapped__ gives access to the original, undecorated function
print(evaluate.__wrapped__("baseline")) # 0.92   (no timing line printed)


# 4. wraps in a decorator that takes arguments
def retry(times: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    print(f"  attempt {attempt} failed")
            raise ConnectionError(f"{func.__name__} failed {times} times")
        return wrapper
    return decorator


calls = {"n": 0}


@retry(times=3)
def fetch_data():
    """Fetch data from a flaky API."""
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError
    return "data"


print(fetch_data())
#   attempt 1 failed
#   attempt 2 failed
# data
print(fetch_data.__name__, "-", fetch_data.__doc__)   # fetch_data - Fetch data from a flaky API.
