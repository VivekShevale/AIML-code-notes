r"""
Topic: Lookarounds (Lookahead and Lookbehind)
---------------------------------------------
Lookarounds CHECK what is before/after a position but do NOT include it in the match
(zero-width assertions).

| Syntax     | Name                 | Meaning                    |
|------------|----------------------|----------------------------|
| X(?=Y)     | positive lookahead   | X only if followed by Y    |
| X(?!Y)     | negative lookahead   | X only if NOT followed by Y|
| (?<=Y)X    | positive lookbehind  | X only if preceded by Y    |
| (?<!Y)X    | negative lookbehind  | X only if NOT preceded by Y|

Note: Python lookbehind must be fixed-width: (?<=Rs\.) is OK, (?<=\d+) is not.
"""

import re

prices = "Pen Rs.20, Book $15, Bag Rs.500, Cap $8"

# 1. Positive lookahead: numbers followed by "kg"
print(re.findall(r"\d+(?=kg)", "5kg 10g 20kg"))         # ['5', '20']

# 2. Negative lookahead: numbers NOT followed by "kg" (and not mid-number)
print(re.findall(r"\b\d+(?!kg|\d)", "5kg 10g 20kg"))    # ['10']

# 3. Positive lookbehind: amounts after "Rs."
print(re.findall(r"(?<=Rs\.)\d+", prices))              # ['20', '500']

# 4. Negative lookbehind: amounts NOT after "$" (and not mid-number)
print(re.findall(r"(?<![$\d])\d+", "Rs.20 $15 Rs.500 $8"))   # ['20', '500']

# 5. Compare with a group: lookbehind returns only the number, no extra text
print(re.findall(r"\$\d+", prices))                     # ['$15', '$8']
print(re.findall(r"(?<=\$)\d+", prices))                # ['15', '8']

# 6. Password rules using several lookaheads at the start
#    (?=.*[a-z]) has a lowercase, (?=.*[A-Z]) uppercase, (?=.*\d) digit,
#    (?=.*[@#$%!]) special char, .{8,} at least 8 chars
strong = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%!]).{8,}$")
for pwd in ["password", "Passw0rd", "Passw0rd!", "P@1a"]:
    print(f"{pwd:10} ->", bool(strong.match(pwd)))
# password   -> False
# Passw0rd   -> False
# Passw0rd!  -> True
# P@1a       -> False

# 7. Insert commas in large numbers (Indian style is different; this is international)
print(re.sub(r"(?<=\d)(?=(\d{3})+$)", ",", "1234567"))   # 1,234,567
