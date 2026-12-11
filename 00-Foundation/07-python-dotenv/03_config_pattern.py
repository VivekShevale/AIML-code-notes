"""
Topic: The Config Pattern (Validate Settings Once, at Startup)
--------------------------------------------------------------
Scattering os.getenv() calls across a project causes bugs: typos in key names, missing keys
found only when that code finally runs, strings used as numbers.

Better: ONE config module that
1. loads .env once
2. checks every REQUIRED key is present, and lists ALL missing keys in one clear error
3. converts types (int, float, bool, list) and checks ranges
4. exposes a single immutable object:  from config import settings

    project/
    ├── .env            (real values, git-ignored)
    ├── .env.example    (fake values, committed)
    ├── config.py       (this pattern)
    └── main.py         from config import settings

pydantic-settings does all of this automatically: see ../04-pydantic/08_pydantic_settings.py
"""

import os
import tempfile
from dataclasses import dataclass
from pathlib import Path

from dotenv import dotenv_values


class ConfigError(Exception):
    """Raised at startup when the configuration is invalid."""


def _to_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    anthropic_api_key: str
    database_url: str
    app_name: str = "notes-api"
    debug: bool = False
    port: int = 8000
    model_name: str = "claude-sonnet-5-5"
    temperature: float = 0.7
    allowed_origins: tuple[str, ...] = ("http://localhost:3000",)

    REQUIRED = ("ANTHROPIC_API_KEY", "DATABASE_URL")

    @classmethod
    def from_env(cls, env_file=None) -> "Settings":
        # .env values first, then real environment variables override them
        values = {**(dotenv_values(env_file) if env_file else {}), **os.environ}

        missing = [key for key in cls.REQUIRED if not values.get(key)]
        if missing:
            raise ConfigError(f"Missing required settings: {', '.join(missing)} (see .env.example)")

        try:
            port = int(values.get("PORT", "8000"))
            temperature = float(values.get("TEMPERATURE", "0.7"))
        except ValueError as e:
            raise ConfigError(f"Invalid number in settings: {e}") from None
        if not 1 <= port <= 65535:
            raise ConfigError(f"PORT must be 1-65535, got {port}")
        if not 0 <= temperature <= 1:
            raise ConfigError(f"TEMPERATURE must be 0-1, got {temperature}")

        origins = values.get("ALLOWED_ORIGINS", "http://localhost:3000")
        return cls(
            anthropic_api_key=values["ANTHROPIC_API_KEY"],
            database_url=values["DATABASE_URL"],
            app_name=values.get("APP_NAME", "notes-api"),
            debug=_to_bool(values.get("DEBUG", "false")),
            port=port,
            model_name=values.get("MODEL_NAME", "claude-sonnet-5-5"),
            temperature=temperature,
            allowed_origins=tuple(o.strip() for o in origins.split(",") if o.strip()),
        )

    def __repr__(self):
        # never print secrets in logs
        return (f"Settings(app_name={self.app_name!r}, debug={self.debug}, port={self.port}, "
                f"model_name={self.model_name!r}, api_key='***{self.anthropic_api_key[-4:]}')")


def write_env(folder: Path, name: str, text: str) -> Path:
    path = folder / name
    path.write_text(text, encoding="utf-8")
    return path


with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)

    # 1. A complete, valid .env
    good = write_env(folder, ".env", """\
ANTHROPIC_API_KEY=sk-demo-abcd1234
DATABASE_URL=sqlite:///notes.db
DEBUG=true
PORT=9000
TEMPERATURE=0.2
ALLOWED_ORIGINS=https://app.example.com, http://localhost:5173
""")
    settings = Settings.from_env(good)
    print(settings)
    # Settings(app_name='notes-api', debug=True, port=9000, model_name='claude-sonnet-5-5', api_key='***1234')
    print(settings.port + 1, settings.debug, settings.allowed_origins)
    # 9001 True ('https://app.example.com', 'http://localhost:5173')

    # 2. Settings are immutable
    try:
        settings.port = 80
    except AttributeError as e:
        print("Error:", type(e).__name__)       # Error: FrozenInstanceError

    # 3. Missing keys: ONE clear error at startup, listing all of them
    try:
        Settings.from_env(write_env(folder, ".env.missing", "DEBUG=true\n"))
    except ConfigError as e:
        print("ConfigError:", e)
    # ConfigError: Missing required settings: ANTHROPIC_API_KEY, DATABASE_URL (see .env.example)

    # 4. Wrong types and ranges are caught too
    for bad_line in ["PORT=eighty", "PORT=70000", "TEMPERATURE=1.5"]:
        bad = write_env(folder, ".env.bad", f"ANTHROPIC_API_KEY=sk-x\nDATABASE_URL=sqlite://\n{bad_line}\n")
        try:
            Settings.from_env(bad)
        except ConfigError as e:
            print("ConfigError:", e)
    # ConfigError: Invalid number in settings: invalid literal for int() with base 10: 'eighty'
    # ConfigError: PORT must be 1-65535, got 70000
    # ConfigError: TEMPERATURE must be 0-1, got 1.5

    # 5. A real environment variable overrides the .env file (e.g. on a production server)
    os.environ["PORT"] = "8080"
    print(Settings.from_env(good).port)         # 8080
    del os.environ["PORT"]

# 6. In a real project:
#    config.py ->  settings = Settings.from_env(".env")     (fails fast if anything is wrong)
#    main.py   ->  from config import settings
#                  client = Anthropic(api_key=settings.anthropic_api_key)
