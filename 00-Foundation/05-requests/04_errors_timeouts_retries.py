"""
Topic: Errors, Timeouts and Retries
-----------------------------------
A 4xx/5xx response does NOT raise an exception by itself. Call r.raise_for_status() to turn
it into requests.HTTPError. Network-level problems DO raise exceptions.

| Exception                    | When                                              |
|------------------------------|---------------------------------------------------|
| requests.HTTPError           | raise_for_status() on a 4xx/5xx response          |
| requests.ConnectionError     | no internet, DNS failure, server refused          |
| requests.Timeout             | server too slow (ConnectTimeout / ReadTimeout)    |
| requests.TooManyRedirects    | redirect loop                                     |
| requests.RequestException    | parent of ALL of the above (catch-all)            |

timeout=10        -> 10 s for connecting AND 10 s for each read
timeout=(3, 30)   -> 3 s to connect, 30 s to read (good for slow AI APIs)

Retries: an HTTPAdapter with urllib3's Retry repeats failed requests automatically,
waiting longer each time (exponential backoff). Retry only safe cases: 429 and 5xx.
"""

import time

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

HTTPBIN = "https://httpbin.org"


def main():
    # 1. raise_for_status turns bad status codes into exceptions
    r = requests.get(f"{HTTPBIN}/status/404", timeout=15)
    print(r.status_code)                        # 404   (no exception yet)
    try:
        r.raise_for_status()
    except requests.HTTPError as e:
        print("HTTPError:", e.response.status_code)     # HTTPError: 404

    # 2. Timeout: the endpoint waits 3 s, we only allow 1 s
    try:
        requests.get(f"{HTTPBIN}/delay/3", timeout=1)
    except requests.Timeout:
        print("Timed out after 1 second")       # Timed out after 1 second

    # 3. Connection error: a domain that doesn't exist
    try:
        requests.get("https://this-domain-does-not-exist-12345.com", timeout=5)
    except requests.ConnectionError:
        print("Could not connect")              # Could not connect

    # 4. A safe request helper: one place that handles every failure
    def fetch_json(url, **kwargs):
        try:
            r = requests.get(url, timeout=(3, 15), **kwargs)
            r.raise_for_status()
            return r.json()
        except requests.HTTPError as e:
            print(f"  server said {e.response.status_code} for {url}")
        except requests.Timeout:
            print(f"  timeout for {url}")
        except requests.RequestException as e:
            print(f"  request failed: {type(e).__name__}")
        return None

    print(fetch_json("https://jsonplaceholder.typicode.com/users/2")["name"])   # Ervin Howell
    print(fetch_json(f"{HTTPBIN}/status/500"))
    #   server said 500 for https://httpbin.org/status/500
    # None

    # 5. Automatic retries with exponential backoff
    retry = Retry(
        total=3,                                # up to 3 retries
        backoff_factor=0.5,                     # waits 0.5 s, 1 s, 2 s between tries
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "POST"],
        raise_on_status=False,                  # give us the last response instead of raising
    )
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))

    start = time.perf_counter()
    r = session.get(f"{HTTPBIN}/status/503", timeout=15)
    print(f"Final status {r.status_code} after retrying for {time.perf_counter() - start:.1f}s")
    # e.g. Final status 503 after retrying for 4.5s   (1 try + 3 retries with waits)

    # 6. Manual retry loop (when you need custom logic, e.g. honour Retry-After)
    for attempt in range(1, 4):
        r = requests.get(f"{HTTPBIN}/status/200", timeout=15)
        if r.status_code not in (429, 500, 502, 503, 504):
            print(f"Attempt {attempt}: success ({r.status_code})")   # Attempt 1: success (200)
            break
        wait = int(r.headers.get("Retry-After", 2 ** attempt))
        print(f"Attempt {attempt}: got {r.status_code}, waiting {wait}s")
        time.sleep(wait)


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
