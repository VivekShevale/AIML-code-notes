# 12. Python for AI Engineering

Everyday Python tools used in AI apps: wrapping LLM calls, streaming tokens, calling REST APIs,
running requests concurrently, logging and command-line scripts.

## 📌 Topics Covered
- Decorators
- Generators and `yield`
- Context managers (`with`)
- `requests` / `httpx`, REST APIs, JSON
- `async` / `await`
- `logging`
- `argparse`

## Setup
```sh
pip install -r requirements.txt       # requests, httpx
```

## Files
| File | Covers | Used in AI for |
|---|---|---|
| [01_decorators.py](01_decorators.py) | Simple, with arguments, `functools.wraps`, timing, retry | Timing/retrying LLM calls, caching, auth checks |
| [02_generators_yield.py](02_generators_yield.py) | `yield`, memory vs list, generator expressions, `yield from` | Streaming tokens, reading huge datasets in batches |
| [03_context_managers.py](03_context_managers.py) | `__enter__`/`__exit__`, `@contextmanager` | Files, DB sessions, HTTP clients, timers |
| [04_rest_api_requests_httpx.py](04_rest_api_requests_httpx.py) | GET/POST, params, headers, JSON, status codes, timeout, errors | Calling model APIs, vector DBs, any web service |
| [05_async_await.py](05_async_await.py) | Coroutines, `asyncio.gather`, sequential vs concurrent | Many LLM/API calls in parallel, FastAPI |
| [06_logging.py](06_logging.py) | Levels, `basicConfig`, format, file handler | Debugging pipelines, production monitoring |
| [07_argparse_cli.py](07_argparse_cli.py) | Positional/optional args, types, defaults, choices, flags | Training/eval scripts: `python train.py --epochs 10` |

## Quick Reference: HTTP Status Codes
| Code | Meaning |
|---|---|
| 200 OK / 201 Created | Success |
| 400 Bad Request / 422 Unprocessable | Invalid input |
| 401 Unauthorized / 403 Forbidden | Missing/invalid API key, no permission |
| 404 Not Found | Wrong URL or resource |
| 429 Too Many Requests | Rate limit hit: wait and retry |
| 500 / 502 / 503 | Server-side problem: retry later |

## Quick Reference: Logging Levels
`DEBUG (10)` < `INFO (20)` < `WARNING (30)` < `ERROR (40)` < `CRITICAL (50)`
Only messages at or above the configured level are shown (default: `WARNING`).

> Full deep-dives: [requests](../../05-requests/), [httpx](../../06-httpx/) (async and streaming), [python-dotenv](../../07-python-dotenv/) (API keys in `.env`).
