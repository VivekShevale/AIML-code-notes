"""
Topic: Read and Write Methods
-----------------------------
| Method             | What it does                                         |
|--------------------|------------------------------------------------------|
| f.read()           | whole file as one string                             |
| f.read(n)          | next n characters                                    |
| f.readline()       | next line (including '\n'), '' at end of file        |
| f.readlines()      | list of all lines                                    |
| for line in f      | loop line by line (memory-efficient for big files)   |
| f.write(s)         | write a string, returns number of characters written |
| f.writelines(list) | write a list of strings (no '\n' added for you)      |
| f.tell()           | current pointer position                             |
| f.seek(pos)        | move pointer to pos                                  |
| f.truncate(size)   | cut the file to 'size' characters                    |
| f.close()          | close the file ('with' does this automatically)      |
"""

from pathlib import Path

BASE = Path(__file__).parent
SAMPLE = BASE / "data" / "sample.txt"
OUT = BASE / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)

# 1. read(): entire content
with open(SAMPLE, encoding="utf-8") as f:
    content = f.read()
print(len(content), "characters read")

# 2. read(n): first n characters
with open(SAMPLE, encoding="utf-8") as f:
    print(f.read(6))                    # Python

# 3. readline(): one line at a time
with open(SAMPLE, encoding="utf-8") as f:
    print(f.readline().strip())         # Python is a high-level programming language. ...
    print(f.readline().strip())         # Files let programs store data permanently.

# 4. readlines(): list of lines
with open(SAMPLE, encoding="utf-8") as f:
    lines = f.readlines()
print(len(lines), "lines")              # 3 lines
print(lines[1])                         # Files let programs store data permanently.\n

# 5. Looping over the file object (best for large files)
with open(SAMPLE, encoding="utf-8") as f:
    for num, line in enumerate(f, start=1):
        print(num, line.strip()[:20])
# 1 Python is a high-lev
# 2 Files let programs s
# 3 Is file handling imp

# 6. write() and writelines()
notes = OUT / "notes.txt"
with open(notes, "w", encoding="utf-8") as f:
    count = f.write("Python file handling\n")
    f.writelines(["read()\n", "write()\n", "close()\n"])
print("write() returned:", count)       # write() returned: 21

# 7. tell() and seek()
with open(notes, encoding="utf-8") as f:
    print(f.tell())                     # 0
    f.read(6)
    print(f.tell())                     # 6
    f.seek(0)
    print(f.read(6))                    # Python

# 8. truncate(): keep only the first 20 characters
with open(notes, "r+", encoding="utf-8") as f:
    f.truncate(20)
print(notes.read_text(encoding="utf-8"))    # Python file handling

# 9. close() and why 'with' is better
f = open(notes, encoding="utf-8")
try:
    print(f.read())
finally:
    f.close()                           # manual close (needs try/finally to be safe)
# Equivalent and cleaner:
with open(notes, encoding="utf-8") as f:
    data = f.read()
print("Closed after with?", f.closed)   # True
