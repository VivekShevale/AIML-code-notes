"""
Topic: dotenv_values, override, find_dotenv and Per-Environment Files
---------------------------------------------------------------------
| Function / option              | What it does                                              |
|--------------------------------|-----------------------------------------------------------|
| dotenv_values(path)            | returns a dict, does NOT change os.environ                |
| load_dotenv(path)              | sets os.environ, but SKIPS keys that already exist        |
| load_dotenv(path, override=True) | sets os.environ and REPLACES existing keys              |
| find_dotenv(usecwd=True)       | searches the current folder, then parent folders, for .env|

Default priority: a real environment variable (set in the shell / server) beats .env.
That's deliberate: production servers set real env vars, and .env is for local development.

Per-environment files: keep .env.dev and .env.prod, pick one with APP_ENV.
"""

import os
import tempfile
from pathlib import Path

from dotenv import dotenv_values, find_dotenv, load_dotenv

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / ".env").write_text("MODEL_NAME=claude-sonnet-5-5\nMAX_TOKENS=1024\nOWNER=Ramesh\n", encoding="utf-8")

    # 1. dotenv_values: read into a dict only
    config = dotenv_values(root / ".env")    # an (ordered) dict of strings
    print(dict(config))             # {'MODEL_NAME': 'claude-sonnet-5-5', 'MAX_TOKENS': '1024', 'OWNER': 'Ramesh'}
    print(os.getenv("OWNER"))       # None   (os.environ untouched)

    # Merge several sources into one dict (later ones win)
    (root / ".env.shared").write_text("MAX_TOKENS=512\nREGION=ap-south-1\n", encoding="utf-8")
    merged = {**dotenv_values(root / ".env.shared"), **dotenv_values(root / ".env")}
    print(merged["MAX_TOKENS"], merged["REGION"])   # 1024 ap-south-1

    # 2. Default: an existing env var is NOT replaced
    os.environ["MODEL_NAME"] = "claude-opus-5-5"    # pretend the shell set this
    load_dotenv(root / ".env")
    print(os.getenv("MODEL_NAME"))  # claude-opus-5-5   (real env var wins)
    print(os.getenv("OWNER"))       # Ramesh            (new key was added)

    # 3. override=True: the .env file wins
    load_dotenv(root / ".env", override=True)
    print(os.getenv("MODEL_NAME"))  # claude-sonnet-5-5

    # 4. find_dotenv: search upwards from the current folder
    nested = root / "project" / "src" / "app"
    nested.mkdir(parents=True)
    old_cwd = os.getcwd()
    os.chdir(nested)
    try:
        found = find_dotenv(usecwd=True)
        print(Path(found).relative_to(root))        # .env   (found 3 folders up)
        print(repr(find_dotenv("no-such.env", usecwd=True)))   # ''  (not found)
    finally:
        os.chdir(old_cwd)

    # 5. Per-environment files selected by APP_ENV
    (root / ".env.dev").write_text("DATABASE_URL=sqlite:///dev.db\nDEBUG=true\n", encoding="utf-8")
    (root / ".env.prod").write_text("DATABASE_URL=postgresql://db.example.com/notes\nDEBUG=false\n", encoding="utf-8")

    def load_for(app_env):
        path = root / f".env.{app_env}"
        if not path.exists():
            raise FileNotFoundError(f"No settings file for APP_ENV={app_env!r}: {path.name}")
        return dotenv_values(path)

    for env in ["dev", "prod"]:
        cfg = load_for(env)
        print(f"{env:5} -> {cfg['DATABASE_URL']} (debug={cfg['DEBUG']})")
    # dev   -> sqlite:///dev.db (debug=true)
    # prod  -> postgresql://db.example.com/notes (debug=false)

    # Typical startup code: APP_ENV comes from the real environment, default "dev"
    os.environ.pop("APP_ENV", None)
    app_env = os.getenv("APP_ENV", "dev")
    print("Running with", app_env, "->", load_for(app_env)["DATABASE_URL"])
    # Running with dev -> sqlite:///dev.db

    try:
        load_for("staging")
    except FileNotFoundError as e:
        print(e)                    # No settings file for APP_ENV='staging': .env.staging

# Clean up the demo variables
for key in ["MODEL_NAME", "MAX_TOKENS", "OWNER"]:
    os.environ.pop(key, None)
