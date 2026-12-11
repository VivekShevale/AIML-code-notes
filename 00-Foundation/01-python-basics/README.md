# Python Basics

Python notes from zero to AI-engineering basics. Every concept has a **small, runnable program**
with a short explanation at the top and the expected output in comments.

## 📌 Topics Covered

### **01. Introduction and Setup** → [01-introduction-and-setup](01-introduction-and-setup/)
- What Python is, features, where it's used
- Installation, editors and IDEs
- Hybrid nature: `.py` → bytecode `.pyc` → Python Virtual Machine
- Virtual environments (`venv`, `uv`), `requirements.txt`

### **02. Basics** → [02-basics](02-basics/)
- Variables, naming rules, keywords
- Data types: numeric, string, boolean, None, sequence, mapping, set, binary
- Operators: arithmetic, assignment, comparison, logical, identity, membership, bitwise
- Indentation, comments
- `print()` with `sep` and `end`
- Typecasting, `input()`

### **03. Strings** → [03-strings](03-strings/)
- Representation, concatenation, repetition, `in`
- Indexing, negative indexing, slicing `[start:end:step]`
- All string methods (case, search, split/join, cleanup/alignment, validation, formatting/translation)
- f-strings

### **04. Lists** → [04-lists](04-lists/)
- Creating, indexing, slicing, nested lists
- List methods and built-in functions
- List comprehensions
- Practice: remove duplicates, matrix transpose, string-length counting

### **05. Tuples, Sets and Dictionaries** → [05-tuples-sets-dicts](05-tuples-sets-dicts/)
- Tuples, sets, dictionaries and all their methods
- Comparison table: list vs tuple vs set vs dict
- Dictionary and set comprehensions

### **06. Control Flow** → [06-control-flow](06-control-flow/)
- `if` / `elif` / `else`, nested `if`
- `for`, `while`, `range()`, `else` on loops
- `break`, `continue`, `pass`
- `enumerate()`, `zip()`
- Practice: logical and pattern programs

### **07. Functions** → [07-functions](07-functions/)
- Parameters, return values, default and keyword arguments
- `*args`, `**kwargs`, scope
- Recursion
- `lambda`, `map`, `filter`, `sorted(key=...)`
- Type hints

### **08. Files** → [08-files](08-files/)
- File types, `open()` and file modes
- Reading and writing text and binary files
- Serialization: `pickle`, `json`, `marshal`
- CSV files, the `os` module, `pathlib`, `.env` files
- Practice: word/sentence counter, electricity-bill generator

### **09. OOP** → [09-oop](09-oop/)
- Classes, objects, `__init__`, attributes, methods
- Static and class methods, `@property`
- Encapsulation: public / `_protected` / `__private`, name mangling, getters/setters
- Abstraction: `abc.ABC`, `@abstractmethod`
- Inheritance, `super()`
- Polymorphism, operator overloading, dunder methods
- Dataclasses
- `__slots__`

### **10. Errors and Exceptions** → [10-exceptions](10-exceptions/)
- `try` / `except` / `else` / `finally`, `raise`, custom exceptions

### **11. Modules and Packages** → [11-modules-packages](11-modules-packages/)
- `import`, aliases, `__name__ == "__main__"`, creating packages
- `pip` and what a library is

### **12. Python for AI Engineering** → [12-python-for-ai-engineering](12-python-for-ai-engineering/)
- Decorators, generators, context managers
- `requests` / `httpx`, REST APIs, JSON
- `async` / `await`, `logging`, `argparse`

### **13. Useful Standard Library** → [13-standard-library](13-standard-library/)
- Iterators vs iterables
- `collections`: `Counter`, `defaultdict`, `deque`, `namedtuple`
- `itertools`
- `datetime`, `math`, `random`, `statistics`

### **14. Threading vs Multiprocessing** → [14-threading-multiprocessing](14-threading-multiprocessing/)
- I/O-bound vs CPU-bound, the GIL
- `threading`, `Lock`, race conditions
- `multiprocessing`, `Pool`, `Queue`
- `concurrent.futures`: `ThreadPoolExecutor` vs `ProcessPoolExecutor`

### **15. Testing with pytest** → [15-testing-pytest](15-testing-pytest/)
- `assert`, `pytest.approx`, `pytest.raises`
- `parametrize`, fixtures, `conftest.py`, `tmp_path`
- Markers: `skip`, `skipif`, `xfail`, custom
- Mocking with `monkeypatch`

### **16. Enum** → [16-enum](16-enum/)
- `Enum` basics, `auto()`, `@unique`, aliases
- `StrEnum`, `IntEnum`, `Flag`
- Enums in practice: methods, `match`-case, JSON, config choices

### **17. functools** → [17-functools](17-functools/)
- `partial`, `reduce`, `wraps`
- `lru_cache` / `cache`, `cached_property`
- `singledispatch`, `total_ordering`

### **18. Copy: Shallow vs Deep** → [18-copy-shallow-vs-deep](18-copy-shallow-vs-deep/)
- Assignment vs copy, `copy.copy`, `copy.deepcopy`
- Copying custom objects
- Common bugs: mutable default arguments, `[[0]*3]*3`, shared config

### **19. Advanced Typing** → [19-advanced-typing](19-advanced-typing/)
- `TypeVar`, generic functions and classes
- `Protocol`, `Callable`
- `Literal`, `Final`, `TypeAlias`, `@overload`

### **20. sys, shutil, subprocess** → [20-sys-shutil-subprocess](20-sys-shutil-subprocess/)
- `sys`: argv, path, exit codes, stdout/stderr
- `shutil`: copy, move, delete trees, archives
- `subprocess`: run commands safely, capture output, timeouts
- Practice: backup script

## 🚀 How to Run
```sh
cd 00-Foundation/01-python-basics/02-basics
python 03_operators.py
```
Requires **Python 3.10+**. Sections 12 and 15 need extra packages (`pip install -r requirements.txt` inside them).
Run section 15's tests with `pytest -v` from inside `15-testing-pytest/`.
