# python-dotenv

API keys, database passwords and settings must **never be written in your code** (they end up
on GitHub). Put them in a `.env` file instead, keep that file out of git, and load it with
**python-dotenv**: it copies the file's `KEY=value` lines into environment variables.

```text
# .env   (never commit this file)
ANTHROPIC_API_KEY=sk-ant-xxxx
DEBUG=true
```
```python
import os
from dotenv import load_dotenv

load_dotenv()                              # reads .env into os.environ
api_key = os.getenv("ANTHROPIC_API_KEY")
```

```sh
pip install -r requirements.txt
```

## 📌 Topics Covered
- Why `.env`: secrets out of code, different settings per machine
- `.env` file syntax: comments, quotes, empty values, `${VAR}` expansion
- `load_dotenv()`, `os.getenv()` with defaults, converting to int / bool / list
- `dotenv_values()`: read into a dict without touching `os.environ`
- `override=True` vs default (real environment variables win)
- `find_dotenv()`: search parent folders for `.env`
- One file per environment: `.env.dev` / `.env.prod` chosen with `APP_ENV`
- A `config.py` pattern that validates required keys at startup
- `.env.example` and `.gitignore` rules

## Files
| File | Covers |
|---|---|
| [.env.example](.env.example) | Template with fake values: copy to `.env` and fill in |
| [.gitignore](.gitignore) | Ignores `.env` and `.env.*`, keeps `.env.example` |
| [01_load_dotenv.py](01_load_dotenv.py) | `load_dotenv`, `os.getenv`, defaults, type conversion |
| [02_dotenv_values_override.py](02_dotenv_values_override.py) | `dotenv_values`, `override`, `find_dotenv`, dev/prod files |
| [03_config_pattern.py](03_config_pattern.py) | One validated config object for the whole app |

The scripts create their own temporary `.env` files, so they run without any setup.

## `.env` Syntax
| Line | Result |
|---|---|
| `KEY=value` | `"value"` |
| `KEY="hello world"` | `"hello world"` (quotes allow spaces) |
| `KEY='no ${EXPANSION}'` | single quotes: taken literally |
| `KEY=` | `""` (empty string) |
| `# comment` | ignored |
| `URL=http://${HOST}:${PORT}` | variables expanded |
| `export KEY=value` | `export` is allowed and ignored |

> Every value is a **string**. `DEBUG=false` gives `"false"`, which is truthy! Convert it yourself (see `01_load_dotenv.py`).

## Cheat Sheet
| Task | Code |
|---|---|
| Load `.env` from the current folder (or parents) | `load_dotenv()` |
| Load a specific file | `load_dotenv(".env.dev")` |
| Let `.env` replace existing env vars | `load_dotenv(override=True)` |
| Read into a dict only | `config = dotenv_values(".env")` |
| Find `.env` in parent folders | `find_dotenv(usecwd=True)` |
| Read with a default | `os.getenv("PORT", "8000")` |
| Required key | `os.environ["API_KEY"]` (KeyError if missing) |

## Rules
1. Add `.env` to `.gitignore` **before** creating it.
2. Commit a `.env.example` with **fake** values so others know which keys exist.
3. Leaked a key in git? **Revoke it** at the provider. Deleting the file isn't enough: it stays in git history.
4. Need validation and types for free? Use **pydantic-settings**: see [../04-pydantic/08_pydantic_settings.py](../04-pydantic/08_pydantic_settings.py).
