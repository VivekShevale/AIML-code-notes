r"""
Practice: Server Log Parser
---------------------------
Problem: From raw web-server log lines, extract IP, timestamp, method, path, status
and response time, then report:
- total requests per status code
- all error requests (status >= 400)
- the slowest request
- requests per IP

Log format:
    192.168.1.10 - [04/Dec/2026:10:15:32] "GET /api/users HTTP/1.1" 200 120ms
"""

import re
from collections import Counter

LOGS = """\
192.168.1.10 - [04/Dec/2026:10:15:32] "GET /api/users HTTP/1.1" 200 120ms
10.0.0.5 - [04/Dec/2026:10:15:40] "POST /api/login HTTP/1.1" 401 45ms
192.168.1.10 - [04/Dec/2026:10:16:01] "GET /api/products?page=2 HTTP/1.1" 200 310ms
172.16.0.2 - [04/Dec/2026:10:16:20] "DELETE /api/users/7 HTTP/1.1" 500 980ms
10.0.0.5 - [04/Dec/2026:10:17:05] "GET /favicon.ico HTTP/1.1" 404 5ms
this line is corrupted and should be skipped
192.168.1.10 - [04/Dec/2026:10:17:45] "PUT /api/users/3 HTTP/1.1" 200 150ms
"""

LOG_PATTERN = re.compile(r"""
    ^(?P<ip>\d{1,3}(?:\.\d{1,3}){3})       # IP address
    \s-\s
    \[(?P<time>[^\]]+)\]                    # timestamp inside [ ]
    \s"(?P<method>GET|POST|PUT|DELETE|PATCH)
    \s(?P<path>\S+)                         # path (no spaces)
    \sHTTP/[\d.]+"
    \s(?P<status>\d{3})
    \s(?P<ms>\d+)ms$
""", re.X)

records = []
for line in LOGS.splitlines():
    m = LOG_PATTERN.match(line)
    if not m:
        print("Skipped:", line)
        continue
    rec = m.groupdict()
    rec["status"] = int(rec["status"])
    rec["ms"] = int(rec["ms"])
    records.append(rec)
# Skipped: this line is corrupted and should be skipped

print("\nParsed requests:", len(records))                  # Parsed requests: 6

print("\nStatus counts:", dict(Counter(r["status"] for r in records)))
# Status counts: {200: 3, 401: 1, 500: 1, 404: 1}

print("\nErrors:")
for r in records:
    if r["status"] >= 400:
        print(f"  {r['status']} {r['method']:6} {r['path']:15} from {r['ip']}")
#   401 POST   /api/login      from 10.0.0.5
#   500 DELETE /api/users/7    from 172.16.0.2
#   404 GET    /favicon.ico    from 10.0.0.5

slowest = max(records, key=lambda r: r["ms"])
print(f"\nSlowest: {slowest['method']} {slowest['path']} took {slowest['ms']}ms")
# Slowest: DELETE /api/users/7 took 980ms

print("\nRequests per IP:", dict(Counter(r["ip"] for r in records)))
# Requests per IP: {'192.168.1.10': 3, '10.0.0.5': 2, '172.16.0.2': 1}
