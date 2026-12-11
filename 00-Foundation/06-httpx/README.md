# httpx

`httpx` is a modern HTTP client for Python. It feels just like `requests`, but it also supports
**async/await**, **HTTP/2**, **streaming** and **built-in test transports**. Most LLM SDKs
(Anthropic, OpenAI) use httpx under the hood.

```python
import httpx

r = httpx.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)
print(r.status_code, r.json()["title"])
```

```sh
pip install -r requirements.txt     # httpx
```

## 📌 Topics Covered
- Sync usage: `httpx.get/post`, `httpx.Client`, `base_url`, params, headers, JSON
- Async usage: `httpx.AsyncClient`, `asyncio.gather`, concurrency limits with a semaphore
- Timeouts (`httpx.Timeout`), connection limits (`httpx.Limits`), retries (`HTTPTransport(retries=)`)
- Errors: `raise_for_status()`, `HTTPStatusError`, `ConnectError`, `TimeoutException`
- Event hooks for logging requests/responses
- Streaming responses: `client.stream()`, `iter_lines()`, `iter_bytes()` (how LLM token streaming is read)
- Testing without the network: `httpx.MockTransport`

## Files
| File | Covers |
|---|---|
| [01_sync_client.py](01_sync_client.py) | Quick calls, `Client`, `base_url`, params, POST JSON |
| [02_async_client.py](02_async_client.py) | `AsyncClient`, sequential vs concurrent timing |
| [03_timeouts_limits_errors.py](03_timeouts_limits_errors.py) | Timeouts, limits, errors, event hooks, retries |
| [04_streaming_responses.py](04_streaming_responses.py) | Read a response piece by piece (SSE / LLM streaming) |
| [05_mock_transport_testing.py](05_mock_transport_testing.py) | Fake API responses for offline tests |
| [practice/concurrent_api_fetcher.py](practice/concurrent_api_fetcher.py) | Fetch many resources concurrently with a limit |

## requests vs httpx
| Feature | `requests` | `httpx` |
|---|---|---|
| API style | `requests.get(...)` | `httpx.get(...)` (almost identical) |
| Reusable connections | `requests.Session()` | `httpx.Client()` |
| **Async / await** | ❌ | ✅ `httpx.AsyncClient()` |
| HTTP/2 | ❌ | ✅ (`pip install httpx[http2]`) |
| Default timeout | **None (can hang forever!)** | 5 seconds |
| Follows redirects by default | ✅ | ❌ (`follow_redirects=True`) |
| Streaming | `stream=True` + `iter_content()` | `client.stream()` + `iter_bytes()/iter_lines()` |
| Built-in mock transport for tests | ❌ | ✅ `httpx.MockTransport` |
| Base URL on the client | ❌ | ✅ `Client(base_url=...)` |
| Best for | simple scripts | async apps, FastAPI, LLM clients |

## Quick Reference
| Task | Code |
|---|---|
| GET with params | `client.get("/posts", params={"userId": 1})` |
| POST JSON | `client.post("/posts", json={...})` |
| Headers | `httpx.Client(headers={"Authorization": "Bearer ..."})` |
| Timeout | `httpx.Client(timeout=httpx.Timeout(10, connect=3))` |
| Error on 4xx/5xx | `r.raise_for_status()` |
| Async call | `async with httpx.AsyncClient() as c: r = await c.get(url)` |
| Many async calls | `await asyncio.gather(*(c.get(u) for u in urls))` |
| Stream | `with client.stream("GET", url) as r: for line in r.iter_lines(): ...` |
| Retries (connection errors) | `httpx.Client(transport=httpx.HTTPTransport(retries=3))` |

> Always reuse ONE client (`with httpx.Client() as client:`) for many requests: it keeps connections
> open and is much faster than calling `httpx.get` in a loop.
