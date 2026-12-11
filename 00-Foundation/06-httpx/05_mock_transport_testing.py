"""
Topic: Testing with httpx.MockTransport (fully offline)
-------------------------------------------------------
Tests should not call real APIs (slow, flaky, rate-limited, may cost money).
httpx.MockTransport lets you plug in a function that RECEIVES the request and RETURNS a fake
response. Your code still builds real requests, so you can check URLs, params and headers.

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"ok": True})

    client = httpx.Client(transport=httpx.MockTransport(handler))

Design tip: let your function ACCEPT a client (dependency injection), so tests can pass a mock.
Works the same for AsyncClient (handler can also be async).
"""

import asyncio
import json

import httpx


# ---------- Code under test ----------
def get_user_name(client: httpx.Client, user_id: int) -> str:
    r = client.get(f"/users/{user_id}")
    if r.status_code == 404:
        return "unknown"
    r.raise_for_status()
    return r.json()["name"]


def create_todo(client: httpx.Client, title: str) -> int:
    r = client.post("/todos", json={"title": title, "completed": False})
    r.raise_for_status()
    return r.json()["id"]


# ---------- Fake server ----------
FAKE_USERS = {1: "Rajesh Kumar", 2: "Ramesh Kumar"}
seen_requests = []


def fake_api(request: httpx.Request) -> httpx.Response:
    seen_requests.append(request)
    if request.method == "GET" and request.url.path.startswith("/users/"):
        user_id = int(request.url.path.split("/")[-1])
        if user_id == 500:
            return httpx.Response(500, json={"error": "server down"})
        if user_id in FAKE_USERS:
            return httpx.Response(200, json={"id": user_id, "name": FAKE_USERS[user_id]})
        return httpx.Response(404, json={"error": "not found"})
    if request.method == "POST" and request.url.path == "/todos":
        return httpx.Response(201, json={"id": 42, **json.loads(request.content)})
    return httpx.Response(400)


client = httpx.Client(base_url="https://api.example.com", transport=httpx.MockTransport(fake_api))

# 1. Normal response
print(get_user_name(client, 1))                 # Rajesh Kumar
assert get_user_name(client, 2) == "Ramesh Kumar"

# 2. 404 handled by our code
print(get_user_name(client, 99))                # unknown

# 3. Error case: 500 must raise
try:
    get_user_name(client, 500)
except httpx.HTTPStatusError as e:
    print("raised:", e.response.status_code)    # raised: 500

# 4. POST: check what our code actually sent
print(create_todo(client, "learn httpx"))       # 42
last = seen_requests[-1]
print(last.method, last.url)                    # POST https://api.example.com/todos
print(last.content)                             # b'{"title": "learn httpx", "completed": false}'

# 5. Simulate a network failure
def offline(request):
    raise httpx.ConnectError("no internet", request=request)


broken = httpx.Client(base_url="https://api.example.com", transport=httpx.MockTransport(offline))
try:
    get_user_name(broken, 1)
except httpx.ConnectError as e:
    print("ConnectError:", e)                   # ConnectError: no internet


# 6. Same idea with AsyncClient
async def async_demo():
    async def handler(request):
        return httpx.Response(200, json={"name": "Suresh"})

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as ac:
        r = await ac.get("https://api.example.com/users/3")
        print("async:", r.json()["name"])       # async: Suresh


asyncio.run(async_demo())

# 7. In pytest (see 01-python-basics/15-testing-pytest) this becomes a fixture:
#    @pytest.fixture
#    def client():
#        return httpx.Client(base_url="https://api.example.com", transport=httpx.MockTransport(fake_api))
#    def test_get_user(client):
#        assert get_user_name(client, 1) == "Rajesh Kumar"
print("all checks passed")                      # all checks passed
