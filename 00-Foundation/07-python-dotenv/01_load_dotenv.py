"""
Topic: load_dotenv and os.getenv
--------------------------------
load_dotenv(path) reads KEY=value lines from a .env file and puts them into os.environ.
After that, read them like any environment variable:

| Code                         | If the key is missing        |
|------------------------------|------------------------------|
| os.getenv("KEY")             | returns None                 |
| os.getenv("KEY", "default")  | returns "default"            |
| os.environ["KEY"]            | raises KeyError (required)   |

Every value is a STRING. Convert numbers, booleans and lists yourself.
This demo writes its own .env into a temporary folder, so no setup is needed.
"""

import os
import tempfile
from pathlib import Path

from dotenv import load_dotenv

ENV_TEXT = """\
# Demo .env file
APP_NAME=notes-api
PORT=8000
DEBUG=false
TEMPERATURE=0.7
ALLOWED_ORIGINS=http://localhost:3000, http://localhost:5173
GREETING="Hello Rajesh, welcome!"
EMPTY_VALUE=
HOST=localhost
BASE_URL=http://${HOST}:${PORT}
"""

with tempfile.TemporaryDirectory() as tmp:
    env_path = Path(tmp) / ".env"
    env_path.write_text(ENV_TEXT, encoding="utf-8")

    # 1. Load the file into os.environ
    loaded = load_dotenv(env_path)
    print("Loaded:", loaded)                    # Loaded: True

# 2. Read values (the temp file is gone, but os.environ keeps the values)
print(os.getenv("APP_NAME"))                    # notes-api
print(os.getenv("GREETING"))                    # Hello Rajesh, welcome!
print(repr(os.getenv("EMPTY_VALUE")))           # ''
print(os.getenv("BASE_URL"))                    # http://localhost:8000   (${VAR} expanded)

# 3. Missing keys: None, a default, or an error
print(os.getenv("MISSING_KEY"))                 # None
print(os.getenv("MODEL_NAME", "claude-haiku-5-5"))   # claude-haiku-5-5
try:
    os.environ["ANTHROPIC_API_KEY"]
except KeyError as e:
    print("Required key missing:", e)           # Required key missing: 'ANTHROPIC_API_KEY'

# 4. Everything is a string: convert it
port = os.getenv("PORT")
print(port, type(port))                         # 8000 <class 'str'>
port = int(os.getenv("PORT", "8000"))
temperature = float(os.getenv("TEMPERATURE", "1.0"))
print(port + 1, temperature * 2)                # 8001 1.4

# 5. The boolean trap: "false" is a non-empty string, so it's truthy
debug_raw = os.getenv("DEBUG")
print(debug_raw, bool(debug_raw))               # false True   (wrong!)


def env_bool(key, default=False):
    value = os.getenv(key)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


print(env_bool("DEBUG"), env_bool("NOT_SET", default=True))   # False True


# 6. Lists: comma-separated values
def env_list(key, default=""):
    return [item.strip() for item in os.getenv(key, default).split(",") if item.strip()]


print(env_list("ALLOWED_ORIGINS"))              # ['http://localhost:3000', 'http://localhost:5173']
print(env_list("NOT_SET"))                      # []

# 7. In a real project it is just two lines at the top of main.py:
#    from dotenv import load_dotenv
#    load_dotenv()          # finds .env in the current folder or its parents
