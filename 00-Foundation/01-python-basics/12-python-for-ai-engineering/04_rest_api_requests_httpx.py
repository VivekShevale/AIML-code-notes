"""
Topic: REST APIs with requests and httpx
----------------------------------------
REST API = a web service you talk to over HTTP, usually exchanging JSON.

| Method | Purpose          | Example                 |
|--------|------------------|-------------------------|
| GET    | Read data        | GET    /posts/1         |
| POST   | Create data      | POST   /posts           |
| PUT    | Replace data     | PUT    /posts/1         |
| PATCH  | Update partially | PATCH  /posts/1         |
| DELETE | Remove data      | DELETE /posts/1         |

requests : the classic, simple, synchronous HTTP library.
httpx    : same API as requests + async support + HTTP/2 (popular in AI SDKs).

Always: set a timeout, check the status code, handle network errors.
Demo API: https://jsonplaceholder.typicode.com (free fake REST API).
"""

import json
import sys

try:
    import httpx
    import requests
except ImportError:
    print("Missing packages. Run:  pip install -r requirements.txt")
    sys.exit(0)

BASE_URL = "https://jsonplaceholder.typicode.com"


def requests_demo():
    print("=== requests ===")

    # 1. GET a single resource
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    print(response.status_code)                 # 200
    print(response.headers["Content-Type"])     # application/json; charset=utf-8
    post = response.json()                      # JSON text -> Python dict
    print(post["title"][:30])                   # sunt aut facere repellat provi

    # 2. GET with query parameters  -> /posts?userId=1
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=10)
    print(response.url)                         # .../posts?userId=1
    print(len(response.json()), "posts")        # 10 posts

    # 3. POST JSON with headers (APIs usually need an API key header)
    headers = {"Authorization": "Bearer YOUR_API_KEY", "Content-Type": "application/json"}
    payload = {"title": "Hello", "body": "From Python", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, headers=headers, timeout=10)
    print(response.status_code)                 # 201 (Created)
    print(json.dumps(response.json(), indent=2))

    # 4. Status code handling
    response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)
    print(response.status_code, response.ok)    # 404 False
    try:
        response.raise_for_status()             # raises HTTPError for 4xx/5xx
    except requests.HTTPError as e:
        print("HTTP error:", e)

    # 5. Session: reuses the connection + shared headers (faster for many calls)
    with requests.Session() as session:
        session.headers.update({"User-Agent": "python-notes-demo"})
        for i in (1, 2):
            print(session.get(f"{BASE_URL}/users/{i}", timeout=10).json()["name"])


def httpx_demo():
    print("\n=== httpx ===")
    # Same style as requests; Client works like Session
    with httpx.Client(base_url=BASE_URL, timeout=10) as client:
        r = client.get("/todos/1")
        print(r.status_code, r.json()["title"])  # 200 delectus aut autem

        r = client.post("/todos", json={"title": "learn httpx", "completed": False})
        print(r.status_code, r.json())           # 201 {..., 'id': 201}
    # Async version: async with httpx.AsyncClient() as client: await client.get(...)
    # (see 05_async_await.py)


def error_handling_demo():
    print("\n=== error handling ===")
    try:
        requests.get("https://httpbin.org/delay/5", timeout=1)   # server too slow
    except requests.Timeout:
        print("Request timed out")
    except requests.ConnectionError:
        print("Could not connect")
    except requests.RequestException as e:      # base class for all requests errors
        print("Request failed:", e)


if __name__ == "__main__":
    try:
        requests_demo()
        httpx_demo()
        error_handling_demo()
    except (requests.ConnectionError, httpx.ConnectError, requests.Timeout, httpx.TimeoutException):
        print("No internet connection: connect and run again.")
