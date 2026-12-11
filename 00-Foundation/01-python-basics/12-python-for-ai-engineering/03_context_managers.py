"""
Topic: Context Managers (the `with` statement)
----------------------------------------------
A context manager sets something up and GUARANTEES cleanup, even if an error occurs.

    with open("f.txt") as f:      # setup: open file
        data = f.read()           # use
                                  # cleanup: file closed automatically

Two ways to create one:
1. A class with __enter__ (setup, return value goes to `as`) and
   __exit__(exc_type, exc_value, traceback) (cleanup; return True to suppress the error)
2. A generator function decorated with @contextlib.contextmanager:
   code before `yield` = setup, code after = cleanup (put it in finally)
"""

import time
from contextlib import contextmanager, suppress


# 1. Class-based context manager
class Timer:
    def __init__(self, label):
        self.label = label

    def __enter__(self):
        self.start = time.perf_counter()
        print(f"[{self.label}] started")
        return self                     # this is what `as t` receives

    def __exit__(self, exc_type, exc_value, traceback):
        elapsed = time.perf_counter() - self.start
        print(f"[{self.label}] finished in {elapsed:.2f}s")
        if exc_type:
            print(f"[{self.label}] error handled: {exc_value}")
        return True                     # True = suppress the exception


with Timer("training") as t:
    time.sleep(0.2)
    print("Inside block, label =", t.label)
# [training] started
# Inside block, label = training
# [training] finished in 0.20s

with Timer("faulty"):
    raise ValueError("bad data")        # cleanup still runs, error suppressed
print("Program continues")


# 2. Generator-based context manager
@contextmanager
def db_connection(name):
    print(f"Connecting to {name}")
    conn = {"name": name, "open": True} # pretend connection object
    try:
        yield conn                      # value for `as`
    finally:
        conn["open"] = False
        print(f"Closed {name}")


with db_connection("users_db") as conn:
    print("Querying", conn["name"])
print("Connection open?", conn["open"])
# Connecting to users_db
# Querying users_db
# Closed users_db
# Connection open? False


# 3. Cleanup runs even when an exception escapes
try:
    with db_connection("orders_db"):
        raise RuntimeError("query failed")
except RuntimeError as e:
    print("Caught:", e)
# Connecting to orders_db / Closed orders_db / Caught: query failed


# 4. Multiple context managers in one with
with Timer("a"), db_connection("cache"):
    print("Using both")


# 5. Built-in helper: suppress specific exceptions
with suppress(FileNotFoundError):
    open("does_not_exist.txt")
print("No crash")

# Real-world context managers: open(), threading.Lock(), sqlite3.connect(),
# requests.Session(), httpx.Client(), tempfile.TemporaryDirectory()
