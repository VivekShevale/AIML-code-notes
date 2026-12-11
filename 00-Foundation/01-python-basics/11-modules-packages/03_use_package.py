"""
Topic: Creating and Using a Package
-----------------------------------
A package is a folder of modules. Here: mypackage/ with math_utils.py and string_utils.py.

Import styles for packages:
    import mypackage                          -> mypackage.add(...)          (via __init__.py)
    from mypackage import add                 -> add(...)                    (via __init__.py)
    from mypackage import math_utils          -> math_utils.factorial(...)
    from mypackage.string_utils import reverse_words
    import mypackage.math_utils as mu         -> mu.PI

Inside a package, modules import each other with relative imports:
    from .math_utils import add       (. = same package, .. = parent package)

Run this file from its own folder so Python can find mypackage (script folder is in sys.path).
"""

# 1. Import the package (runs mypackage/__init__.py)
import mypackage
print(mypackage.add(1, 2, 3))                   # 6
print(mypackage.__version__)                    # 1.0.0

# 2. Import names exposed by __init__.py
from mypackage import is_palindrome, word_count
print(is_palindrome("Nitin"))                   # True
print(word_count("Python is fun"))              # 3

# 3. Import a submodule
from mypackage import math_utils
print(math_utils.factorial(5))                  # 120
print(math_utils.is_prime(11))                  # True

# 4. Import a function not exposed in __init__.py, straight from its module
from mypackage.string_utils import reverse_words
print(reverse_words("I love Python"))           # Python love I

# 5. Submodule with alias
import mypackage.math_utils as mu
print(mu.PI)                                    # 3.14159

# 6. What does the package export?
print(mypackage.__all__)
# ['add', 'factorial', 'is_prime', 'is_palindrome', 'word_count']
