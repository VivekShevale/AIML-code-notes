# 11. Modules and Packages

## 📌 Topics Covered
- `import`, `from ... import`, `as` aliases, `import *`, `sys.path`, `dir()`
- `__name__ == "__main__"`
- Creating and using a package
- `pip` and what a library is

## Files
| File | Covers |
|---|---|
| [01_imports_aliases.py](01_imports_aliases.py) | All import styles, aliases, where Python looks for modules |
| [02_main_guard.py](02_main_guard.py) | `__name__`, running vs importing a file |
| [mypackage/](mypackage/) | A small package: `__init__.py`, `math_utils.py`, `string_utils.py` |
| [03_use_package.py](03_use_package.py) | Importing from your own package |

## Module vs Package vs Library
| Term | What it is | Example |
|---|---|---|
| **Module** | A single `.py` file with functions/classes/variables | `math`, `math_utils.py` |
| **Package** | A folder of modules (usually with `__init__.py`) | `mypackage/`, `json/` |
| **Library** | A collection of packages/modules you install and reuse | `requests`, `numpy`, `pandas` |
| **Standard library** | Modules that ship with Python, no install needed | `os`, `sys`, `json`, `csv`, `math` |
| **Framework** | A library that dictates the app's structure, calls your code | Django, FastAPI |

## pip (Package Installer for Python)
pip downloads libraries from **PyPI** (https://pypi.org). Use it inside a virtual environment.
```sh
pip install requests              # install latest
pip install requests==2.32.3      # exact version
pip install "pandas>=2.0"         # minimum version
pip install --upgrade requests    # upgrade (short: -U)
pip uninstall requests            # remove
pip list                          # all installed packages
pip show requests                 # version, location, dependencies
pip freeze > requirements.txt     # save exact versions
pip install -r requirements.txt   # install from file
python -m pip install requests    # safest form: uses the pip of THIS python
```

## Package Layout
```
11-modules-packages/
├── 03_use_package.py       # from mypackage import ...
└── mypackage/
    ├── __init__.py         # runs on "import mypackage"; defines the public API
    ├── math_utils.py
    └── string_utils.py
```
