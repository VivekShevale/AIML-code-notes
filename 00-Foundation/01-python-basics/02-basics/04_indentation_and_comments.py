"""
Topic: Indentation and Comments
-------------------------------
Indentation: Python uses leading whitespace (not { }) to define code blocks.
- Every line in a block must have the SAME indentation.
- Standard is 4 spaces. Do not mix tabs and spaces.
- A colon (:) always starts a new indented block (if, for, while, def, class...).

Common indentation errors:
- IndentationError: expected an indented block       -> nothing indented after ':'
- IndentationError: unexpected indent                -> extra spaces where no block starts
- IndentationError: unindent does not match any outer indentation level
- TabError: inconsistent use of tabs and spaces

Comments: ignored by Python, written for humans.
- Single-line: starts with #
- Multiline:   several # lines, or a triple-quoted string (''' ''') not assigned to anything
- Docstring:   triple-quoted string as the first line of a module/function/class (like this one)
"""

# This is a single-line comment

marks = 75

# Correct indentation: 4 spaces per level
if marks >= 40:
    print("Pass")                 # inside if-block
    if marks >= 75:
        print("Distinction")      # nested block: 8 spaces
print("Done")                     # back at top level, always runs
# Pass
# Distinction
# Done

# Multiline comment using several #
# Line one of the explanation
# Line two of the explanation

"""
Multiline comment using a triple-quoted string.
Python creates the string and throws it away because it's not assigned.
"""


def greet(name):
    """Return a greeting message. (This is a docstring.)"""
    return f"Hello, {name}"       # inline comment


print(greet("Rajesh"))             # Hello, Rajesh
print(greet.__doc__)              # Return a greeting message. (This is a docstring.)

# Demonstrating an IndentationError safely using compile()
bad_code = "if True:\nprint('hi')"
try:
    compile(bad_code, "<demo>", "exec")
except IndentationError as e:
    print("Error:", e.msg)        # Error: expected an indented block after 'if' statement on line 1
