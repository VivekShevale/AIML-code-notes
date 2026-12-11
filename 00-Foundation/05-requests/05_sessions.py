"""
Topic: requests.Session
-----------------------
requests.get() opens a NEW connection every call. A Session:
- reuses the TCP/TLS connection (much faster for many calls to the same server)
- keeps headers, auth and params you set once for every request
- stores cookies between requests automatically (like a browser)

    with requests.Session() as s:
        s.headers.update({"Authorization": "Bearer KEY"})
        s.get(url1, timeout=10)
        s.get(url2, timeout=10)

Use a Session whenever you call the same API more than a few times.
"""

import time

import requests

BASE = "https://jsonplaceholder.typicode.com"
HTTPBIN = "https://httpbin.org"


def main():
    # 1. Speed: 10 calls without vs with a Session (timings vary)
    start = time.perf_counter()
    for i in range(1, 11):
        requests.get(f"{BASE}/todos/{i}", timeout=10)
    print(f"Without session: {time.perf_counter() - start:.2f}s")   # e.g. Without session: 2.40s

    start = time.perf_counter()
    with requests.Session() as s:
        for i in range(1, 11):
            s.get(f"{BASE}/todos/{i}", timeout=10)
    print(f"With session:    {time.perf_counter() - start:.2f}s")   # e.g. With session:    0.60s

    # 2. Shared headers for every request in the session
    with requests.Session() as s:
        s.headers.update({"User-Agent": "aiml-notes/1.0", "Authorization": "Bearer demo-token"})
        echoed = s.get(f"{HTTPBIN}/headers", timeout=15).json()["headers"]
        print(echoed["User-Agent"], "|", echoed["Authorization"])   # aiml-notes/1.0 | Bearer demo-token

        # per-request headers are merged with the session headers
        echoed = s.get(f"{HTTPBIN}/headers", headers={"X-Course": "Python"}, timeout=15).json()["headers"]
        print(echoed["X-Course"], "|", echoed["Authorization"])      # Python | Bearer demo-token

    # 3. Cookies are remembered automatically
    with requests.Session() as s:
        s.get(f"{HTTPBIN}/cookies/set", params={"user": "suresh"}, timeout=15)
        print(s.cookies.get("user"))            # suresh
        print(s.get(f"{HTTPBIN}/cookies", timeout=15).json())   # {'cookies': {'user': 'suresh'}}

    # Without a session, cookies are forgotten between calls
    requests.get(f"{HTTPBIN}/cookies/set", params={"user": "suresh"}, timeout=15)
    print(requests.get(f"{HTTPBIN}/cookies", timeout=15).json())  # {'cookies': {}}

    # 4. A small API client class built on a Session (common real-world pattern)
    class TodoClient:
        def __init__(self, base_url, token=None):
            self.base_url = base_url
            self.session = requests.Session()
            if token:
                self.session.headers["Authorization"] = f"Bearer {token}"

        def get_todo(self, todo_id):
            r = self.session.get(f"{self.base_url}/todos/{todo_id}", timeout=10)
            r.raise_for_status()
            return r.json()

        def close(self):
            self.session.close()

    client = TodoClient(BASE, token="demo")
    print(client.get_todo(2)["title"])          # quis ut nam facilis et officia qui
    client.close()


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
