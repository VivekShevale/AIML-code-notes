"""
mypackage: a small example package.

__init__.py runs once when the package is imported. Use it to:
- mark the folder as a regular package
- expose a clean public API (so users can write `from mypackage import add`)
- set package-level values like __version__
"""

from .math_utils import add, factorial, is_prime
from .string_utils import is_palindrome, word_count

__version__ = "1.0.0"

# Names exported by `from mypackage import *`
__all__ = ["add", "factorial", "is_prime", "is_palindrome", "word_count"]
