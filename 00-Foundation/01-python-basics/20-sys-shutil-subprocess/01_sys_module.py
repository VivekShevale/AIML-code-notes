"""
Topic: sys Module
-----------------
`sys` gives access to the running Python interpreter.

| Attribute / function   | Use                                                   |
|------------------------|-------------------------------------------------------|
| sys.argv               | command-line arguments                                |
| sys.path               | where `import` looks for modules                      |
| sys.version_info       | Python version (compare with tuples)                  |
| sys.platform           | operating system                                      |
| sys.executable         | full path of the running python                       |
| sys.exit(code)         | stop the program with an exit code                    |
| sys.stdout / stderr    | output streams                                        |
| sys.getsizeof(obj)     | bytes used by an object                               |
| sys.getrecursionlimit()| max recursion depth                                   |

Try:  python 01_sys_module.py hello 42
Values marked "e.g." depend on your machine.
"""

import sys

# 1. Command-line arguments
print("Script:", sys.argv[0])           # e.g. Script: 01_sys_module.py
print("Arguments:", sys.argv[1:])       # Arguments: []   (or ['hello', '42'] if you pass them)
name = sys.argv[1] if len(sys.argv) > 1 else "Rajesh"     # default when nothing is passed
print("Hello,", name)                   # Hello, Rajesh

# 2. Python version and platform
print(sys.version.split()[0])           # e.g. 3.11.9
print(sys.version_info >= (3, 10))      # True
print(sys.platform)                     # e.g. win32
print(sys.executable)                   # e.g. C:\...\Python311\python.exe

# 3. sys.path: folders searched by import (first = the script's folder)
print(len(sys.path) > 0, sys.path[0].endswith("20-sys-shutil-subprocess"))   # True True
# sys.path.append("my_libs")  -> lets you import modules from another folder (prefer packages)

# 4. stdout vs stderr: errors go to a separate stream (shown in red in many terminals)
sys.stdout.write("normal output\n")     # normal output
sys.stderr.write("error output\n")      # error output   (goes to stderr)
print("also stderr", file=sys.stderr)   # also stderr

# 5. sys.exit: stop with an exit code (0 = OK, anything else = error)
#    It raises SystemExit, so we can catch it here just to show it.
try:
    sys.exit(2)
except SystemExit as e:
    print("Exit code would be:", e.code)    # Exit code would be: 2


def main() -> int:
    if len(sys.argv) > 5:
        print("Too many arguments", file=sys.stderr)
        return 1
    return 0


code = main()
print("main() returned", code)          # main() returned 0
# Real scripts end with:   sys.exit(main())   -> the shell sees the code ($? or %ERRORLEVEL%)

# 6. Object sizes in bytes
print(sys.getsizeof(0), sys.getsizeof(10**100))   # e.g. 28 72
print(sys.getsizeof([]), sys.getsizeof([1, 2, 3]))   # e.g. 56 88
print(sys.getsizeof("a" * 100))         # e.g. 149

# 7. Recursion limit
print(sys.getrecursionlimit())          # e.g. 1000


def depth(n):
    return depth(n + 1)


try:
    depth(0)
except RecursionError as e:
    print("RecursionError:", e)         # RecursionError: maximum recursion depth exceeded

# 8. Loaded modules
print("json" in sys.modules)            # False  (not imported yet)
import json  # noqa: E402
print("json" in sys.modules)            # True
