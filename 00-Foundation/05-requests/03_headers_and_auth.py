"""
Topic: Headers and Authentication
---------------------------------
Headers are key-value metadata sent with a request (who you are, what format you want, your key).

| Header / argument                          | Purpose                                   |
|--------------------------------------------|-------------------------------------------|
| headers={"User-Agent": "my-app/1.0"}       | identify your client                      |
| headers={"Accept": "application/json"}     | ask for JSON back                         |
| headers={"Authorization": "Bearer <KEY>"}  | API key / token auth (most AI APIs)       |
| headers={"x-api-key": "<KEY>"}             | some APIs use a custom key header         |
| auth=("user", "password")                  | HTTP Basic auth                           |

Never hard-code real keys: load them from .env (see ../07-python-dotenv).
httpbin.org echoes headers back and has test endpoints for each auth type.
"""

import os

import requests

HTTPBIN = "https://httpbin.org"


def main():
    # 1. Sending custom headers
    headers = {"User-Agent": "aiml-notes/1.0", "Accept": "application/json"}
    r = requests.get(f"{HTTPBIN}/headers", headers=headers, timeout=15)
    echoed = r.json()["headers"]
    print(echoed["User-Agent"], "|", echoed["Accept"])     # aiml-notes/1.0 | application/json

    # 2. Default User-Agent if you don't set one
    r = requests.get(f"{HTTPBIN}/user-agent", timeout=15)
    print(r.json()["user-agent"])               # e.g. python-requests/2.34.2

    # 3. Reading response headers (case-insensitive)
    print(r.headers["content-type"], r.headers.get("X-Missing", "not sent"))
    # application/json not sent

    # 4. Bearer token: how most AI/LLM APIs authenticate
    token = os.getenv("DEMO_API_TOKEN", "demo-token-123")   # real code: load from .env
    r = requests.get(f"{HTTPBIN}/bearer", headers={"Authorization": f"Bearer {token}"}, timeout=15)
    print(r.status_code, r.json())              # 200 {'authenticated': True, 'token': 'demo-token-123'}

    r = requests.get(f"{HTTPBIN}/bearer", timeout=15)       # no token
    print(r.status_code)                        # 401  (Unauthorized)

    # 5. Basic auth: username + password
    r = requests.get(f"{HTTPBIN}/basic-auth/ramesh/secret123", auth=("ramesh", "secret123"), timeout=15)
    print(r.status_code, r.json())              # 200 {'authenticated': True, 'user': 'ramesh', 'authorized': True}
    r = requests.get(f"{HTTPBIN}/basic-auth/ramesh/secret123", auth=("ramesh", "wrong"), timeout=15)
    print(r.status_code)                        # 401

    # 6. A reusable auth header builder
    def auth_headers(api_key: str) -> dict:
        return {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    print(auth_headers("sk-xyz"))
    # {'Authorization': 'Bearer sk-xyz', 'Content-Type': 'application/json'}


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
