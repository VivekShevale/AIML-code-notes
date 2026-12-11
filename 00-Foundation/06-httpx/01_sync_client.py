"""
Topic: httpx Sync Client
------------------------
Quick one-off calls use module functions; many calls should share ONE Client.

| Call                                   | Use                                       |
|----------------------------------------|-------------------------------------------|
| httpx.get(url, params=, timeout=)      | single quick request                      |
| httpx.Client(base_url=, headers=, ...) | reuse connections + shared settings       |
| client.get / post / put / patch / delete | HTTP methods                            |
| r.status_code, r.json(), r.text        | read the response                         |
| r.headers, r.url, r.elapsed            | response metadata                         |

API used: https://jsonplaceholder.typicode.com (free fake REST API).
"""

import sys

import httpx

BASE = "https://jsonplaceholder.typicode.com"


def main():
    # 1. Quick one-off GET
    r = httpx.get(f"{BASE}/todos/1", timeout=10)
    print(r.status_code)                    # 200
    print(r.json())                         # {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
    print(r.headers["content-type"])        # application/json; charset=utf-8

    # 2. A Client with base_url, shared headers and timeout
    with httpx.Client(base_url=BASE, headers={"User-Agent": "notes-demo/1.0"}, timeout=10) as client:
        # 3. Query parameters
        r = client.get("/posts", params={"userId": 1})
        posts = r.json()
        print(len(posts), r.url)            # 10 https://jsonplaceholder.typicode.com/posts?userId=1

        # 4. POST JSON (the fake API echoes it back with a new id)
        new_post = {"title": "httpx notes", "body": "Learning httpx", "userId": 1}
        r = client.post("/posts", json=new_post)
        print(r.status_code, r.json()["id"])   # 201 101

        # 5. PUT, PATCH, DELETE
        print(client.put("/posts/1", json={"id": 1, "title": "updated"}).status_code)   # 200
        print(client.patch("/posts/1", json={"title": "patched"}).json()["title"])       # patched
        print(client.delete("/posts/1").status_code)                                     # 200

        # 6. 404 does NOT raise by default: check status_code (or raise_for_status, see 03)
        r = client.get("/posts/99999")
        print(r.status_code, r.is_success, r.is_error)   # 404 False True

        # 7. Response metadata
        r = client.get("/users/1")
        print(r.json()["name"], r.http_version)          # Leanne Graham HTTP/1.1
        print(f"took {r.elapsed.total_seconds():.2f}s")  # e.g. took 0.12s

    # 8. Redirects are NOT followed by default (unlike requests)
    r = httpx.get("https://httpbin.org/redirect/1", timeout=10)
    print(r.status_code)                                 # 302
    r = httpx.get("https://httpbin.org/redirect/1", timeout=10, follow_redirects=True)
    print(r.status_code, r.url)                          # 200 https://httpbin.org/get


if __name__ == "__main__":
    try:
        main()
    except (httpx.ConnectError, httpx.TimeoutException) as e:
        sys.exit(f"Network problem ({type(e).__name__}). Check your internet connection and try again.")
    except httpx.HTTPError as e:
        sys.exit(f"HTTP error: {e}")
