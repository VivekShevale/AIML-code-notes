"""
Topic: if __name__ == "__main__":
---------------------------------
Every module has a built-in variable __name__:
- Run directly   (python 02_main_guard.py) -> __name__ == "__main__"
- Imported       (import xyz)              -> __name__ == "xyz" (the module name)

So code under the guard runs ONLY when the file is executed directly, not when it's imported.
Use it for: demos, tests, CLI entry points. Keep reusable functions above it.
"""


def area(length, width):
    """Reusable function: available to anyone who imports this file."""
    return length * width


def main():
    print("__name__ is:", __name__)     # __name__ is: __main__
    print("Area:", area(4, 5))          # Area: 20


# This line runs on import too
print("Module loaded")

if __name__ == "__main__":
    main()

# Try it:
#   python 02_main_guard.py                     -> Module loaded / __name__ is: __main__ / Area: 20
#   python -c "import importlib; m = importlib.import_module('02_main_guard'); print(m.area(2, 3))"
#                                               -> Module loaded / 6   (main() did NOT run)
