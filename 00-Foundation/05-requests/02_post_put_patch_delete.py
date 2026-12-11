"""
Topic: POST, PUT, PATCH and DELETE
----------------------------------
These methods SEND data to the server in the request body.

| Argument   | Sends                         | Content-Type set automatically         |
|------------|-------------------------------|----------------------------------------|
| json=dict  | JSON body                     | application/json                       |
| data=dict  | HTML form fields              | application/x-www-form-urlencoded      |
| data=str   | raw text you prepared         | (none, set it yourself)                |

jsonplaceholder is a FAKE API: it answers like a real one but doesn't actually save anything.
httpbin.org/anything echoes back exactly what you sent, so you can see the difference.
"""

import requests

BASE = "https://jsonplaceholder.typicode.com"


def main():
    # 1. POST: create a new resource (status 201 Created)
    new_post = {"title": "Learning requests", "body": "POST sends data", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=new_post, timeout=10)
    print(r.status_code)                        # 201
    print(r.json())
    # {'title': 'Learning requests', 'body': 'POST sends data', 'userId': 1, 'id': 101}

    # 2. PUT: replace the WHOLE resource
    r = requests.put(f"{BASE}/posts/1", json={"id": 1, "title": "New title", "body": "New body", "userId": 1}, timeout=10)
    print(r.status_code, r.json()["title"])     # 200 New title

    # 3. PATCH: change only some fields
    r = requests.patch(f"{BASE}/posts/1", json={"title": "Only the title changed"}, timeout=10)
    print(r.status_code, r.json()["title"], "| body kept:", bool(r.json()["body"]))
    # 200 Only the title changed | body kept: True

    # 4. DELETE: remove a resource
    r = requests.delete(f"{BASE}/posts/1", timeout=10)
    print(r.status_code, r.json())              # 200 {}

    # 5. json= vs data=: see what the server receives
    payload = {"name": "Rajesh Kumar", "role": "student"}
    as_json = requests.post("https://httpbin.org/anything", json=payload, timeout=15).json()
    as_form = requests.post("https://httpbin.org/anything", data=payload, timeout=15).json()
    print(as_json["headers"]["Content-Type"], "->", as_json["json"])
    # application/json -> {'name': 'Rajesh Kumar', 'role': 'student'}
    print(as_form["headers"]["Content-Type"], "->", as_form["form"])
    # application/x-www-form-urlencoded -> {'name': 'Rajesh Kumar', 'role': 'student'}

    # 6. Practical: create several records in a loop
    for name in ["Ramesh", "Suresh"]:
        r = requests.post(f"{BASE}/users", json={"name": name}, timeout=10)
        print(f"Created {r.json()['name']} with id {r.json()['id']}")
    # Created Ramesh with id 11
    # Created Suresh with id 11   (fake API: nothing is really saved, so the id repeats)


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
