"""
Topic: open() and File Modes
----------------------------
Syntax:  f = open(file, mode="r", encoding=None)

- file     : path of the file
- mode     : how to open it (r, w, a, rb, wb, r+, w+, a+, x)
- encoding : use "utf-8" for text files so the code behaves the same on every OS

Every opened file must be closed: f.close(), or better, use 'with' (auto-closes).
"""

from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)
file = OUT / "modes_demo.txt"

# 1. "w": write. Creates the file, ERASES old content
with open(file, "w", encoding="utf-8") as f:
    f.write("Line 1\n")
print(file.read_text(encoding="utf-8"), end="")    # Line 1

# 2. "a": append. Adds to the end, keeps old content
with open(file, "a", encoding="utf-8") as f:
    f.write("Line 2\n")
print(file.read_text(encoding="utf-8"), end="")    # Line 1 / Line 2

# 3. "r": read (default mode). File must exist
with open(file, encoding="utf-8") as f:
    print(f.read(), end="")                        # Line 1 / Line 2

try:
    open(OUT / "missing.txt", "r")
except FileNotFoundError as e:
    print("r on missing file ->", type(e).__name__)  # FileNotFoundError

# 4. "r+": read AND write, no truncation, pointer at start (overwrites characters)
with open(file, "r+", encoding="utf-8") as f:
    f.write("LINE")                                # overwrites "Line" of line 1
    f.seek(0)                                      # move pointer back to start
    print(f.read(), end="")                        # LINE 1 / Line 2

# 5. "w+": read AND write, but ERASES first
with open(file, "w+", encoding="utf-8") as f:
    f.write("Fresh start\n")
    f.seek(0)
    print(f.read(), end="")                        # Fresh start

# 6. "a+": read AND append, pointer at end
with open(file, "a+", encoding="utf-8") as f:
    f.write("Appended\n")
    f.seek(0)                                      # must seek to start to read
    print(f.read(), end="")                        # Fresh start / Appended

# 7. "x": exclusive create. Fails if the file already exists
try:
    open(file, "x")
except FileExistsError:
    print("x on existing file -> FileExistsError")

# 8. "wb" / "rb": binary write and read (bytes, not str)
bfile = OUT / "modes_demo.bin"
with open(bfile, "wb") as f:
    f.write(b"\x50\x79")                           # bytes for "Py"
with open(bfile, "rb") as f:
    print(f.read())                                # b'Py'

# 9. Without 'with': you must close the file yourself
f = open(file, encoding="utf-8")
print(f.closed)                                    # False
f.close()
print(f.closed)                                    # True
