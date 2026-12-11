"""
Topic: GET Requests and the Response Object
-------------------------------------------
GET asks a server for data. requests sends it and returns a Response object.

    r = requests.get(url, params={...}, timeout=10)

| Response attribute   | Gives                                            |
|----------------------|--------------------------------------------------|
| r.status_code        | 200, 404, 500 ...                                |
| r.ok                 | True if status_code < 400                        |
| r.json()             | body parsed from JSON into dict/list             |
| r.text               | body as a string                                 |
| r.content            | body as raw bytes (images, files)                |
| r.headers            | response headers (case-insensitive dict)         |
| r.url                | final URL (with query params, after redirects)   |
| r.elapsed            | how long the request took                        |

Always pass timeout= so a dead server can't freeze your program.
"""

import requests

BASE = "https://jsonplaceholder.typicode.com"


def main():
    # 1. Simple GET
    r = requests.get(f"{BASE}/todos/1", timeout=10)
    print(r.status_code, r.ok)                  # 200 True
    print(r.json())
    # {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}

    # 2. Reading the response
    print(r.headers["Content-Type"])            # application/json; charset=utf-8
    print(type(r.text), type(r.content))        # <class 'str'> <class 'bytes'>
    print(f"Took {r.elapsed.total_seconds():.2f}s")   # e.g. Took 0.25s

    # 3. Query parameters: requests builds ?userId=1&_limit=3 for you
    r = requests.get(f"{BASE}/posts", params={"userId": 1, "_limit": 3}, timeout=10)
    print(r.url)                                # https://jsonplaceholder.typicode.com/posts?userId=1&_limit=3
    posts = r.json()                            # a list of dicts
    print(len(posts), posts[0]["id"])           # 3 1

    # 4. Working with JSON data
    user = requests.get(f"{BASE}/users/1", timeout=10).json()
    print(user["name"], "-", user["address"]["city"])   # Leanne Graham - Gwenborough

    todos = requests.get(f"{BASE}/todos", params={"userId": 1}, timeout=10).json()
    done = sum(t["completed"] for t in todos)
    print(f"User 1 finished {done} of {len(todos)} todos")   # User 1 finished 11 of 20 todos

    # 5. A resource that doesn't exist: no exception, just a 404
    r = requests.get(f"{BASE}/todos/99999", timeout=10)
    print(r.status_code, r.ok, r.json())        # 404 False {}

    # 6. Always check the status before using the data
    if r.status_code == 200:
        print(r.json()["title"])
    else:
        print("Not found, skipping")            # Not found, skipping


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
