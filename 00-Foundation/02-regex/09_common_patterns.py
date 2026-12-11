r"""
Topic: Common Real-World Patterns
---------------------------------
Ready-to-use patterns. Use re.fullmatch() for VALIDATION (whole string must match)
and re.findall() for EXTRACTION (find inside larger text).

Note: these patterns are practical, not 100% RFC-perfect. For serious email/URL
validation in production, use a library (e.g. email-validator, pydantic).
"""

import re

PATTERNS = {
    "email":    r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "phone_in": r"(?:\+91[\s-]?)?[6-9]\d{9}",                 # Indian mobile
    "url":      r"https?://[\w.-]+(?:\.[a-z]{2,})(?:/[\w./?%&=-]*)?",
    "date":     r"(0[1-9]|[12]\d|3[01])[/-](0[1-9]|1[0-2])[/-](\d{4})",   # DD/MM/YYYY
    "time_24":  r"([01]\d|2[0-3]):[0-5]\d",
    "pincode":  r"[1-9]\d{5}",
    "ipv4":     r"(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)",
    "username": r"[a-zA-Z][a-zA-Z0-9_]{2,15}",               # 3-16 chars, starts with letter
    "hex_color": r"#(?:[0-9a-fA-F]{3}){1,2}",
    "password": r"(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^\w\s]).{8,}",
}


def is_valid(kind, value):
    return re.fullmatch(PATTERNS[kind], value) is not None


# 1. Validation
tests = {
    "email":     ["rajesh.k@gmail.com", "bad@com", "a@b.co.in"],
    "phone_in":  ["9876543210", "+91 9876543210", "1234567890"],
    "date":      ["04/12/2026", "32/01/2026", "15-08-1947"],
    "time_24":   ["23:59", "24:00"],
    "pincode":   ["380015", "012345"],
    "ipv4":      ["192.168.1.1", "256.1.1.1"],
    "username":  ["rajesh_21", "2rajesh"],
    "hex_color": ["#FFF", "#ff5733", "#12345"],
    "password":  ["Secure@123", "weakpass"],
}
for kind, values in tests.items():
    for v in values:
        print(f"{kind:9} {v:18} -> {is_valid(kind, v)}")
# email     rajesh.k@gmail.com -> True
# email     bad@com            -> False
# email     a@b.co.in          -> True
# phone_in  9876543210         -> True
# phone_in  +91 9876543210     -> True
# phone_in  1234567890         -> False
# date      04/12/2026         -> True
# date      32/01/2026         -> False
# date      15-08-1947         -> True
# time_24   23:59              -> True
# time_24   24:00              -> False
# pincode   380015             -> True
# pincode   012345             -> False
# ipv4      192.168.1.1        -> True
# ipv4      256.1.1.1          -> False
# username  rajesh_21          -> True
# username  2rajesh            -> False
# hex_color #FFF               -> True
# hex_color #ff5733            -> True
# hex_color #12345             -> False
# password  Secure@123         -> True
# password  weakpass           -> False

# 2. Extraction from free text
text = """Contact rajesh@example.com or hr@company.co.in.
Call 9876543210. Docs: https://docs.python.org/3/library/re.html
Server 10.0.0.1 went down on 04/12/2026 at 14:30."""

print(re.findall(PATTERNS["email"], text))
# ['rajesh@example.com', 'hr@company.co.in']
print(re.findall(PATTERNS["url"], text))
# ['https://docs.python.org/3/library/re.html']
print(re.findall(r"\b" + PATTERNS["ipv4"] + r"\b", text))
# ['10.0.0.1']
print([m.group() for m in re.finditer(PATTERNS["date"], text)])
# ['04/12/2026']
