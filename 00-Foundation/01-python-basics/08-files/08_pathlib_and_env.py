"""
Topic: pathlib and .env Files
-----------------------------
pathlib (Python 3.4+) is the modern, object-oriented way to work with paths.
Paths are objects and are joined with the / operator. It works on every OS.

| os / os.path               | pathlib                       |
|----------------------------|-------------------------------|
| os.getcwd()                | Path.cwd()                    |
| os.path.join(a, "b.txt")   | Path(a) / "b.txt"             |
| os.path.exists(p)          | p.exists()                    |
| os.listdir(p)              | p.iterdir()                   |
| os.makedirs(p)             | p.mkdir(parents=True)         |
| open(p).read()             | p.read_text()                 |

.env file: stores config and secrets (API keys, DB URLs) as KEY=VALUE lines OUTSIDE the code.
Add .env to .gitignore; commit a .env.example with dummy values instead.
In real projects use python-dotenv:   pip install python-dotenv
    from dotenv import load_dotenv
    load_dotenv()                      # reads .env into os.environ
    key = os.getenv("API_KEY")
"""

import os
from pathlib import Path

# 1. Building paths
BASE = Path(__file__).parent            # folder containing this script
DATA = BASE / "data"
sample = DATA / "sample.txt"
print(sample.relative_to(BASE))         # data\sample.txt (data/sample.txt on Linux)
print(Path.cwd().is_dir())              # True

# 2. Parts of a path
print(sample.name)                      # sample.txt
print(sample.stem)                      # sample
print(sample.suffix)                    # .txt
print(sample.parent.name)               # data

# 3. Checking
print(sample.exists(), sample.is_file(), DATA.is_dir())     # True True True

# 4. Reading and writing in one line
OUT = DATA / "output"
OUT.mkdir(parents=True, exist_ok=True)
note = OUT / "pathlib_note.txt"
note.write_text("Written with pathlib\n", encoding="utf-8")
print(note.read_text(encoding="utf-8"), end="")             # Written with pathlib

# 5. Listing and searching
print(sorted(p.name for p in DATA.iterdir() if p.is_file()))   # ['.env.example', 'sample.csv', 'sample.txt']
print([p.name for p in DATA.glob("*.csv")])                   # ['sample.csv']

# 6. Renaming and deleting
moved = note.with_suffix(".md")
note.rename(moved)
print(moved.name)                       # pathlib_note.md
moved.unlink()                          # delete the file


# 7. Reading a .env file manually (what python-dotenv does for you)
def load_env(path):
    """Read KEY=VALUE lines into os.environ, skipping blanks and comments."""
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env(DATA / ".env.example")         # in a real project: load_env(BASE / ".env")
print(os.getenv("APP_NAME"))            # NotesApp
print(os.getenv("DEBUG") == "true")     # True   (env values are always strings)
print(os.getenv("DB_URL"))              # sqlite:///notes.db
print(os.getenv("TIMEOUT", "30"))       # 30     (default when key is missing)
