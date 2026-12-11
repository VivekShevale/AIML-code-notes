"""
Topic: pydantic-settings (Typed App Configuration)
--------------------------------------------------
BaseSettings reads values from ENVIRONMENT VARIABLES and .env files, converts and validates
them, and gives you one typed config object. No more os.getenv("PORT") returning a string.

    pip install pydantic-settings

    class Settings(BaseSettings):
        model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_")
        port: int = 8000

Priority (highest first): arguments passed in code > environment variables > .env file > defaults.
Matching is case-insensitive: field `api_key` reads env var API_KEY (or APP_API_KEY with a prefix).
SecretStr hides secret values when printed or logged.
"""

import os
import tempfile
from pathlib import Path

try:
    from pydantic import Field, SecretStr, ValidationError
    from pydantic_settings import BaseSettings, SettingsConfigDict
except ImportError:
    raise SystemExit("Install it first: pip install pydantic-settings")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_", env_file=None, extra="ignore")

    app_name: str = "notes-api"
    debug: bool = False
    port: int = Field(default=8000, ge=1, le=65535)
    model_name: str = "claude-sonnet-5-5"
    allowed_origins: list[str] = ["http://localhost:3000"]
    api_key: SecretStr                      # required, hidden when printed


# 1. Values from environment variables (set here for the demo; normally set in the shell/.env)
os.environ.update({
    "APP_API_KEY": "sk-demo-123",
    "APP_DEBUG": "true",                    # string -> bool
    "APP_PORT": "9000",                     # string -> int
    "APP_ALLOWED_ORIGINS": '["https://a.com", "https://b.com"]',   # lists are given as JSON
})
settings = Settings()
print(settings.debug, settings.port, type(settings.port))   # True 9000 <class 'int'>
print(settings.allowed_origins)             # ['https://a.com', 'https://b.com']
print(settings.model_name)                  # claude-sonnet-5-5   (default)

# 2. SecretStr: hidden unless you ask for it explicitly
print(settings.api_key)                     # **********
print(settings.api_key.get_secret_value())  # sk-demo-123

# 3. Invalid config fails at startup with a clear message (better than crashing later)
os.environ["APP_PORT"] = "99999"
try:
    Settings()
except ValidationError as e:
    print(e.errors()[0]["loc"], e.errors()[0]["msg"])   # ('port',) Input should be less than or equal to 65535
os.environ["APP_PORT"] = "9000"

# 4. Reading from a .env file
for key in ["APP_API_KEY", "APP_DEBUG", "APP_PORT", "APP_ALLOWED_ORIGINS"]:
    os.environ.pop(key)                     # clear env vars so the .env file is used


class FileSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file_encoding="utf-8", extra="ignore")
    database_url: str
    max_tokens: int = 1024


with tempfile.TemporaryDirectory() as tmp:
    env_file = Path(tmp) / ".env"
    env_file.write_text("DATABASE_URL=postgresql://localhost/notes\nMAX_TOKENS=2048\n")
    cfg = FileSettings(_env_file=env_file)
    print(cfg.database_url, cfg.max_tokens)     # postgresql://localhost/notes 2048

# 5. Typical project pattern: create settings ONCE and import it everywhere
#    config.py:   settings = Settings()
#    main.py:     from config import settings
