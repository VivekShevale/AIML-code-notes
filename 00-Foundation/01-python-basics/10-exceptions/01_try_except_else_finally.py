"""
Topic: try / except / else / finally
------------------------------------
An exception is an error that happens while the program runs. If it isn't handled,
the program crashes with a traceback. try/except lets you handle it and continue.

Syntax:
    try:
        risky code
    except SomeError as e:
        runs if SomeError happened (e = the exception object)
    else:
        runs if NO exception happened
    finally:
        ALWAYS runs (cleanup)
"""

# 1. Without handling, this line would crash the program:
# print(10 / 0)          # ZeroDivisionError: division by zero

# 2. Basic try / except
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")          # Cannot divide by zero
print("Program continues")                  # Program continues


# 3. Full structure: try / except / else / finally
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  except: b is zero")
    else:
        print("  else: result =", result)
    finally:
        print("  finally: always runs")


print("divide(10, 2):")
divide(10, 2)       # else: result = 5.0 / finally: always runs
print("divide(10, 0):")
divide(10, 0)       # except: b is zero / finally: always runs


# 4. Multiple except blocks: the first matching one runs
def convert(value, index):
    try:
        numbers = [10, 20, 30]
        return numbers[index] / int(value)
    except ValueError:
        return "ValueError: not a number"
    except IndexError:
        return "IndexError: bad index"
    except ZeroDivisionError:
        return "ZeroDivisionError: value is 0"


print(convert("5", 1))      # 4.0
print(convert("abc", 1))    # ValueError: not a number
print(convert("5", 9))      # IndexError: bad index
print(convert("0", 0))      # ZeroDivisionError: value is 0

# 5. Catching several exceptions in one block (tuple)
for data in ["12", "x", None]:
    try:
        print(int(data) * 2)
    except (ValueError, TypeError) as e:
        print("Bad input:", type(e).__name__)
# 24 / Bad input: ValueError / Bad input: TypeError

# 6. The exception object: type, message, args
try:
    {"name": "Ram"}["age"]
except KeyError as e:
    print(type(e).__name__)     # KeyError
    print(e)                    # 'age'
    print(e.args)               # ('age',)

# 7. Catching the parent class catches all its children
try:
    [1, 2, 3][10]
except LookupError as e:        # parent of IndexError and KeyError
    print("LookupError caught:", type(e).__name__)  # LookupError caught: IndexError

# 8. Generic catch-all: put it LAST, and print what happened
try:
    "5" + 5
except ValueError:
    print("value problem")
except Exception as e:          # catches any normal exception
    print("Unexpected:", type(e).__name__, "-", e)
# Unexpected: TypeError - can only concatenate str (not "int") to str

# 9. Nested try: inner errors handled inside, outer errors outside
try:
    nums = [1, 2, 3]
    try:
        print(nums[1] / 0)
    except ZeroDivisionError:
        print("Inner: division by zero")
    print(nums[5])
except IndexError:
    print("Outer: index out of range")
# Inner: division by zero / Outer: index out of range

# 10. finally runs even when the function returns early
def read_config():
    try:
        return "config loaded"
    finally:
        print("finally: closing resources")


print(read_config())    # finally: closing resources / config loaded
