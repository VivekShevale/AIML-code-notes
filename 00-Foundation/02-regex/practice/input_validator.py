r"""
Practice: Sign-up Form Validator
--------------------------------
Problem: Validate a user's sign-up data and report every invalid field with a reason.
Rules:
- name     : letters and spaces only, 2-30 chars
- email    : basic email format
- phone    : 10-digit Indian mobile starting with 6-9 (optional +91)
- password : 8+ chars with lowercase, uppercase, digit and special char
- dob      : DD/MM/YYYY
"""

import re

RULES = {
    "name":     (r"[A-Za-z ]{2,30}", "letters and spaces only, 2-30 characters"),
    "email":    (r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "must look like name@domain.com"),
    "phone":    (r"(?:\+91[\s-]?)?[6-9]\d{9}", "10 digits starting with 6-9"),
    "password": (r"(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^\w\s]).{8,}",
                 "8+ chars with upper, lower, digit and special char"),
    "dob":      (r"(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/\d{4}", "format DD/MM/YYYY"),
}

COMPILED = {field: (re.compile(p), msg) for field, (p, msg) in RULES.items()}


def validate(form: dict) -> dict:
    """Return {field: error_message} for every invalid field (empty dict = all valid)."""
    errors = {}
    for field, (pattern, msg) in COMPILED.items():
        value = form.get(field, "").strip()
        if not pattern.fullmatch(value):
            errors[field] = msg
    return errors


forms = [
    {"name": "Ramesh Kumar", "email": "rajesh@gmail.com", "phone": "+91 9876543210",
     "password": "Strong@123", "dob": "15/08/2004"},
    {"name": "R4jesh", "email": "rajesh@gmail", "phone": "12345",
     "password": "weak", "dob": "2004-08-15"},
]

for i, form in enumerate(forms, 1):
    errors = validate(form)
    if not errors:
        print(f"Form {i}: all fields valid")
    else:
        print(f"Form {i}: {len(errors)} error(s)")
        for field, msg in errors.items():
            print(f"  - {field}: {msg}")
# Form 1: all fields valid
# Form 2: 5 error(s)
#   - name: letters and spaces only, 2-30 characters
#   - email: must look like name@domain.com
#   - phone: 10 digits starting with 6-9
#   - password: 8+ chars with upper, lower, digit and special char
#   - dob: format DD/MM/YYYY
