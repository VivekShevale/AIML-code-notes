# requests

`requests` is the most popular Python library for making **HTTP requests**: calling REST APIs,
downloading files, sending data to servers. In AI work you use it to call model APIs,
fetch datasets and talk to your own backend.

```python
import requests
r = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=10)
print(r.status_code, r.json())
```

```sh
pip install -r requirements.txt
```

## 📌 Topics Covered
- HTTP basics: URL, methods, headers, body, status codes
- `GET` with query params; the `Response` object (`status_code`, `json()`, `text`, `headers`, `url`)
- `POST`, `PUT`, `PATCH`, `DELETE`; sending JSON vs form data
- Custom headers, Bearer token auth, Basic auth
- Errors: `raise_for_status()`, `timeout=`, exception types, automatic retries (`HTTPAdapter` + `Retry`)
- `Session`: reuse connections, shared headers, cookies
- Streaming downloads and file uploads
- Practice: weather report from a real free API (Open-Meteo)

## Files
| File | Covers |
|---|---|
| [01_get_requests.py](01_get_requests.py) | GET, params, reading the response |
| [02_post_put_patch_delete.py](02_post_put_patch_delete.py) | Sending data with the other methods |
| [03_headers_and_auth.py](03_headers_and_auth.py) | Headers, Bearer token, Basic auth |
| [04_errors_timeouts_retries.py](04_errors_timeouts_retries.py) | Error handling, timeouts, retries |
| [05_sessions.py](05_sessions.py) | `requests.Session` |
| [06_download_upload_files.py](06_download_upload_files.py) | Streaming download, file upload |
| [practice/weather_report.py](practice/weather_report.py) | Current weather for 3 cities + advice |

Test APIs used: [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com) (fake REST data) and
[httpbin.org](https://httpbin.org) (echoes back what you send). Every script prints a friendly message when offline.

## HTTP Methods
| Method | Purpose | Has body? | Example |
|---|---|---|---|
| `GET` | Read data | No | Get a user |
| `POST` | Create new data | Yes | Create a user |
| `PUT` | Replace data completely | Yes | Replace a user's whole record |
| `PATCH` | Update part of data | Yes | Change only the email |
| `DELETE` | Remove data | Usually no | Delete a user |

## Status Codes
| Code | Meaning | Typical cause |
|---|---|---|
| `200` OK | Success | GET/PUT/PATCH worked |
| `201` Created | New resource created | POST worked |
| `204` No Content | Success, empty body | DELETE worked |
| `301` / `302` | Redirect | Moved URL (requests follows automatically) |
| `400` Bad Request | Invalid input | Wrong JSON / missing field |
| `401` Unauthorized | Not logged in | Missing/invalid API key |
| `403` Forbidden | Logged in but not allowed | No permission |
| `404` Not Found | Doesn't exist | Wrong URL or id |
| `429` Too Many Requests | Rate limited | Too many calls; wait and retry |
| `500` Internal Server Error | Server bug | Retry later |
| `502` / `503` / `504` | Gateway / unavailable / timeout | Server overloaded; retry with backoff |

> 2xx = success, 3xx = redirect, 4xx = **your** mistake, 5xx = **server's** problem.

## Cheat Sheet
| Task | Code |
|---|---|
| GET with params | `requests.get(url, params={"q": "ai"}, timeout=10)` |
| POST JSON | `requests.post(url, json={"name": "Ram"}, timeout=10)` |
| POST form data | `requests.post(url, data={"name": "Ram"}, timeout=10)` |
| Headers | `requests.get(url, headers={"Authorization": "Bearer KEY"})` |
| Basic auth | `requests.get(url, auth=("user", "pass"))` |
| Parse JSON | `r.json()` |
| Raise on 4xx/5xx | `r.raise_for_status()` |
| Download big file | `requests.get(url, stream=True)` + `r.iter_content()` |
| Upload file | `requests.post(url, files={"file": open(path, "rb")})` |
| Reuse connection | `with requests.Session() as s: s.get(...)` |

> Always pass `timeout=`. Without it, a request can hang **forever**.
> Async or HTTP/2 needed? See [06-httpx](../06-httpx/). Keep API keys in `.env`: see [07-python-dotenv](../07-python-dotenv/).
