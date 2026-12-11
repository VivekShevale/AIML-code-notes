"""
Topic: Timeouts, Limits, Errors, Event Hooks and Retries
--------------------------------------------------------
| Tool                                   | Purpose                                               |
|----------------------------------------|-------------------------------------------------------|
| httpx.Timeout(10, connect=3)           | max seconds per phase: connect, read, write, pool     |
| httpx.Limits(max_connections=10, ...)  | cap open connections (protect you and the server)     |
| r.raise_for_status()                   | turn 4xx/5xx into httpx.HTTPStatusError               |
| event_hooks={"request": [...], ...}    | run a function on every request / response (logging)  |
| httpx.HTTPTransport(retries=3)         | retry failed CONNECTIONS (not 500 responses)          |

Exception tree (catch the most specific first):
    httpx.HTTPError
    ├── httpx.HTTPStatusError        (raise_for_status on 4xx/5xx)
    └── httpx.RequestError
        ├── httpx.TransportError
        │   ├── httpx.TimeoutException  (ConnectTimeout, ReadTimeout, ...)
        │   └── httpx.ConnectError      (DNS failure, refused, offline)
        └── ...
"""

import sys
import time

import httpx

# 1. Timeout per phase: 3 s to connect, 2 s for everything else
timeout = httpx.Timeout(2.0, connect=3.0)
with httpx.Client(timeout=timeout) as client:
    try:
        client.get("https://httpbin.org/delay/5")          # server waits 5 s > read timeout 2 s
    except httpx.ReadTimeout:
        print("1. ReadTimeout: server too slow")           # 1. ReadTimeout: server too slow
    except (httpx.ConnectError, httpx.ConnectTimeout):
        sys.exit("Network problem. Check your internet connection and try again.")

# 2. raise_for_status: 4xx/5xx become exceptions
with httpx.Client(timeout=10) as client:
    for code in (200, 404, 503):
        try:
            r = client.get(f"https://httpbin.org/status/{code}")
            r.raise_for_status()
            print(f"2. {code}: OK")
        except httpx.HTTPStatusError as e:
            print(f"2. {code}: {e.response.status_code} {e.response.reason_phrase}")
        except httpx.RequestError as e:
            sys.exit(f"Network problem ({type(e).__name__}). Check your internet connection.")
# 2. 200: OK
# 2. 404: 404 Not Found
# 2. 503: 503 Service Unavailable

# 3. Connection errors (bad host / offline)
try:
    httpx.get("https://this-domain-does-not-exist.invalid/", timeout=5)
except httpx.ConnectError:
    print("3. ConnectError: host not reachable")           # 3. ConnectError: host not reachable

# 4. Limits: at most 5 open connections, keep 2 idle ones alive
limits = httpx.Limits(max_connections=5, max_keepalive_connections=2)
with httpx.Client(limits=limits, timeout=10) as client:
    print("4. limits set:", limits)
    # 4. limits set: Limits(max_connections=5, max_keepalive_connections=2, keepalive_expiry=5.0)


# 5. Event hooks: log every request and response
def log_request(request: httpx.Request):
    print(f"5. --> {request.method} {request.url.path}")


def log_response(response: httpx.Response):
    print(f"5. <-- {response.status_code} {response.request.url.path}")


hooks = {"request": [log_request], "response": [log_response]}
try:
    with httpx.Client(base_url="https://jsonplaceholder.typicode.com", event_hooks=hooks, timeout=10) as client:
        client.get("/posts/1")
        client.get("/users/2")
except httpx.RequestError:
    sys.exit("Network problem. Check your internet connection and try again.")
# 5. --> GET /posts/1
# 5. <-- 200 /posts/1
# 5. --> GET /users/2
# 5. <-- 200 /users/2

# 6. Transport retries: retry CONNECTION failures (DNS, refused) a few times
transport = httpx.HTTPTransport(retries=2)
with httpx.Client(transport=transport, timeout=3) as client:
    start = time.perf_counter()
    try:
        client.get("https://this-domain-does-not-exist.invalid/")
    except httpx.ConnectError:
        print(f"6. gave up after retries ({time.perf_counter() - start:.1f}s)")   # e.g. 6. gave up after retries (0.6s)


# 7. Retrying on 5xx responses needs your own loop (with backoff)
def get_with_retry(client: httpx.Client, url: str, attempts: int = 3) -> httpx.Response:
    for attempt in range(1, attempts + 1):
        r = client.get(url)
        if r.status_code < 500:
            return r
        print(f"7. attempt {attempt}: {r.status_code}, retrying...")
        time.sleep(0.5 * attempt)           # backoff: wait longer each time
    r.raise_for_status()
    return r


with httpx.Client(timeout=10) as client:
    try:
        get_with_retry(client, "https://httpbin.org/status/500")
    except httpx.HTTPStatusError as e:
        print("7. still failing:", e.response.status_code)
    except httpx.RequestError:
        sys.exit("Network problem. Check your internet connection and try again.")
# 7. attempt 1: 500, retrying...
# 7. attempt 2: 500, retrying...
# 7. attempt 3: 500, retrying...
# 7. still failing: 500
