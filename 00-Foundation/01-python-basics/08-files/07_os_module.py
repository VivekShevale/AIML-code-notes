"""
Topic: The os Module
--------------------
The os module talks to the operating system: folders, paths, files, environment variables.

| Function                  | Purpose                                  |
|---------------------------|------------------------------------------|
| os.getcwd()               | current working directory                |
| os.chdir(path)            | change the working directory             |
| os.listdir(path)          | names of files/folders in a directory    |
| os.mkdir(path)            | create one folder                        |
| os.makedirs(path, exist_ok=True) | create nested folders             |
| os.path.exists(path)      | does the file/folder exist?              |
| os.path.isfile / isdir    | is it a file / a folder?                 |
| os.path.join(a, b)        | build a path with the right separator    |
| os.path.getsize(path)     | size in bytes                            |
| os.rename(old, new)       | rename / move                            |
| os.remove(path)           | delete a file                            |
| os.rmdir(path)            | delete an EMPTY folder                   |
| os.environ / os.getenv    | environment variables                    |
"""

import os

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")

# 1. getcwd(): where Python was started from (NOT necessarily where this file is)
print("CWD:", os.getcwd())
print("Script folder:", BASE)

# 2. listdir(): contents of a folder
print(sorted(os.listdir(DATA)))         # ['.env.example', 'output', 'sample.csv', 'sample.txt'] (output only after running other scripts)

# 3. Checking whether a path exists, and what it is
sample = os.path.join(DATA, "sample.txt")
print(os.path.exists(sample))           # True
print(os.path.isfile(sample))           # True
print(os.path.isdir(DATA))              # True
print(os.path.exists(os.path.join(DATA, "nope.txt")))   # False

# 4. Creating folders
out = os.path.join(DATA, "output", "reports", "2026")
os.makedirs(out, exist_ok=True)         # creates all missing levels, no error if present
print("Created:", os.path.isdir(out))   # Created: True

# 5. Creating, renaming and deleting a file
tmp = os.path.join(out, "temp.txt")
with open(tmp, "w") as f:
    f.write("temporary")
print(os.path.getsize(tmp), "bytes")    # 9 bytes
new_name = os.path.join(out, "renamed.txt")
os.rename(tmp, new_name)
os.remove(new_name)
os.rmdir(out)                           # folder is empty now, so it can be removed
print("Still exists?", os.path.exists(out))     # Still exists? False

# 6. Splitting paths
print(os.path.basename(sample))         # sample.txt
print(os.path.splitext(sample)[1])      # .txt

# 7. Walking through a folder tree
for folder, subfolders, files in os.walk(DATA):
    print(os.path.relpath(folder, BASE), "->", sorted(files))

# 8. Environment variables
print(os.getenv("PATH") is not None)    # True
print(os.getenv("MY_SECRET", "not set"))    # not set (default when missing)
