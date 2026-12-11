"""
Topic: Logging
--------------
Use logging instead of print() for anything beyond quick tests:
levels, timestamps, file output, and you can turn messages on/off without editing code.

| Level    | When to use                                      |
|----------|--------------------------------------------------|
| DEBUG    | Detailed info for diagnosing problems            |
| INFO     | Normal events: "model loaded", "request sent"    |
| WARNING  | Something unexpected, app still works (default)  |
| ERROR    | An operation failed                              |
| CRITICAL | The app cannot continue                          |

Best practice: one logger per module ->  logger = logging.getLogger(__name__)
Format codes: %(asctime)s %(levelname)s %(name)s %(message)s %(filename)s %(lineno)d
"""

import logging
from pathlib import Path

# 1. basicConfig: configure the root logger once, at program start
logging.basicConfig(
    level=logging.DEBUG,                                    # show DEBUG and above
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
)

# 2. The five levels
logging.debug("Debug details: x=42")
logging.info("Application started")
logging.warning("Disk space low")
logging.error("Failed to connect to DB")
logging.critical("System crash!")
# 14:05:01 | DEBUG    | root | Debug details: x=42
# 14:05:01 | INFO     | root | Application started ...

# 3. Named logger (recommended)
logger = logging.getLogger("rag_app")
logger.info("Loading embeddings model")

# 4. Log variables: pass them as arguments (formatted only if the message is emitted)
user, tokens = "rajesh", 512
logger.info("User %s used %d tokens", user, tokens)

# 5. Logging exceptions with traceback
try:
    1 / 0
except ZeroDivisionError:
    logger.exception("Calculation failed")     # ERROR level + full traceback

# 6. File handler: also write logs to logs/app.log next to this script
log_dir = Path(__file__).parent / "logs"
log_dir.mkdir(exist_ok=True)

file_handler = logging.FileHandler(log_dir / "app.log", encoding="utf-8")
file_handler.setLevel(logging.WARNING)                     # file gets WARNING+ only
file_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
logger.addHandler(file_handler)

logger.info("Console only (below WARNING)")
logger.warning("Rate limit close: written to console AND file")
logger.error("API returned 500: written to console AND file")

# 7. Change the level at runtime: hide noisy messages
logger.setLevel(logging.WARNING)
logger.info("This is hidden now")
logger.warning("Still visible")

# Quiet a chatty third-party library:
logging.getLogger("httpx").setLevel(logging.WARNING)

print("Log file:", log_dir / "app.log")
print((log_dir / "app.log").read_text(encoding="utf-8"))
