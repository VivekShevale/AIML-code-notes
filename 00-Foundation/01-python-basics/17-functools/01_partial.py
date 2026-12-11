"""
Topic: functools.partial
------------------------
partial(func, *args, **kwargs) returns a NEW function with some arguments already filled in.

    from functools import partial
    square = partial(pow, exp=2)
    square(5)       # 25

Useful to:
- make specialised versions of a general function
- pass a function with fixed settings where only a 1-argument function is accepted
  (map, sorted key, callbacks, thread targets)
"""

from functools import partial


# 1. Pre-filling arguments of your own function
def power(base, exp):
    return base ** exp


square = partial(power, exp=2)
cube = partial(power, exp=3)
print(square(5), cube(2))           # 25 8

# The partial object remembers what was filled in
print(square.func.__name__, square.keywords)    # power {'exp': 2}


# 2. Positional pre-filling fills from the LEFT
def greet(greeting, name):
    return f"{greeting}, {name}!"


hello = partial(greet, "Hello")
print(hello("Rajesh"))              # Hello, Rajesh!

# 3. Built-in functions: int with a fixed base
binary_to_int = partial(int, base=2)
hex_to_int = partial(int, base=16)
print(binary_to_int("1010"), hex_to_int("ff"))  # 10 255
print(list(map(binary_to_int, ["1", "10", "11"])))   # [1, 2, 3]

# 4. print with fixed settings
print_csv = partial(print, sep=",")
print_csv("Ram", 21, "AIML")        # Ram,21,AIML

# 5. sorted with a fixed key
sort_by_length = partial(sorted, key=len)
print(sort_by_length(["banana", "kiwi", "apple"]))   # ['kiwi', 'apple', 'banana']

students = [("Ramesh", 72), ("Suresh", 91), ("Yogesh", 85)]
by_marks_desc = partial(sorted, key=lambda s: s[1], reverse=True)
print([name for name, _ in by_marks_desc(students)])  # ['Suresh', 'Yogesh', 'Ramesh']

# 6. Keyword arguments can still be overridden later
print(square(3, exp=4))             # 81


# 7. Practical: one generic API caller, specialised per model
def call_llm(prompt, model, temperature=0.7, max_tokens=256):
    return f"[{model} t={temperature} max={max_tokens}] {prompt}"


fast_llm = partial(call_llm, model="claude-haiku-5-5", max_tokens=128)
precise_llm = partial(call_llm, model="claude-opus-5-5", temperature=0.0)
print(fast_llm("Summarise this"))   # [claude-haiku-5-5 t=0.7 max=128] Summarise this
print(precise_llm("Solve 2x+3=7"))  # [claude-opus-5-5 t=0.0 max=256] Solve 2x+3=7

# 8. partial vs lambda: both work; partial is clearer and can be inspected/pickled
square_lambda = lambda b: power(b, 2)
print(square_lambda(6) == square(6))    # True
