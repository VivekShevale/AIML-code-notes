"""
Topic: Hybrid Nature of Python (Compiled + Interpreted)
-------------------------------------------------------
Python is both compiled AND interpreted:

    hello.py  --(compile)-->  bytecode (.pyc)  --(interpret)-->  Python Virtual Machine (PVM)  -->  output
    source        step 1        low-level,         step 2          executes bytecode
                                platform-independent               instruction by instruction

- Step 1: CPython compiles your source code to BYTECODE automatically (you never run a compiler).
- Step 2: The PVM interprets that bytecode.
- Imported modules get their .pyc cached in a __pycache__/ folder, so the next run skips step 1.

Compiled (C/C++): source -> machine code once -> fast, but platform-specific.
Interpreted (pure): source read line by line every time -> slower.
Python: compiles to bytecode (portable) + PVM interprets it -> "hybrid".
"""

import dis
import py_compile


def add(a, b):
    return a + b


# 1. See the bytecode that the PVM actually runs
print("Bytecode of add():")
dis.dis(add)
# LOAD_FAST  a
# LOAD_FAST  b
# BINARY_OP  + ...
# RETURN_VALUE


# 2. Manually compile this file into a .pyc (normally done automatically on import)
pyc_path = py_compile.compile(__file__)
print("\nCompiled bytecode saved at:", pyc_path)
# ...\__pycache__\02_hybrid_nature.cpython-311.pyc
