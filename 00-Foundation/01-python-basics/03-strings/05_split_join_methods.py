"""
Topic: Split and Join Methods
-----------------------------
| Method                     | Returns                                                  |
|----------------------------|----------------------------------------------------------|
| split(sep, maxsplit)       | list, splitting from the LEFT (default sep = whitespace) |
| rsplit(sep, maxsplit)      | list, splitting from the RIGHT                           |
| splitlines()               | list of lines (splits on \n, \r\n)                       |
| partition(sep)             | 3-tuple (before, sep, after) at FIRST sep                |
| rpartition(sep)            | 3-tuple (before, sep, after) at LAST sep                 |
| sep.join(iterable)         | one string, items joined by sep (items must be str)      |
"""

# 1. split()
s = "Python is easy to learn"
print(s.split())                    # ['Python', 'is', 'easy', 'to', 'learn']
print("a,b,,c".split(","))          # ['a', 'b', '', 'c']
print("a b c d".split(" ", 2))      # ['a', 'b', 'c d']   (maxsplit=2)
print("  extra   spaces ".split())  # ['extra', 'spaces'] (no-arg split ignores extra spaces)

# 2. rsplit()
path = "home/user/docs/file.txt"
print(path.rsplit("/", 1))          # ['home/user/docs', 'file.txt']

# 3. splitlines()
text = "line one\nline two\r\nline three"
print(text.splitlines())            # ['line one', 'line two', 'line three']

# 4. partition()
email = "rajesh@gmail.com"
print(email.partition("@"))         # ('rajesh', '@', 'gmail.com')
print("no-at".partition("@"))       # ('no-at', '', '')

# 5. rpartition()
file = "archive.tar.gz"
print(file.rpartition("."))         # ('archive.tar', '.', 'gz')

# 6. join(): opposite of split
words = ["Python", "is", "fun"]
print(" ".join(words))              # Python is fun
print("-".join(words))              # Python-is-fun
print("".join(["a", "b", "c"]))     # abc
print(", ".join(str(n) for n in [1, 2, 3]))   # 1, 2, 3 (numbers must be converted to str)

# 7. Practical: reverse the words of a sentence
print(" ".join(s.split()[::-1]))    # learn to easy is Python
