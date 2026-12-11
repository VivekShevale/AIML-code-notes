"""
Topic: Cleanup and Alignment Methods
------------------------------------
| Method                  | What it does                                              |
|-------------------------|-----------------------------------------------------------|
| strip(chars)            | remove chars from BOTH ends (default: whitespace)         |
| lstrip(chars)           | remove from LEFT end                                      |
| rstrip(chars)           | remove from RIGHT end                                     |
| center(width, fill)     | center text in width, padded with fill (default space)    |
| ljust(width, fill)      | left-align, pad on right                                  |
| rjust(width, fill)      | right-align, pad on left                                  |
| zfill(width)            | pad with zeros on the left (keeps +/- sign first)         |
| expandtabs(tabsize)     | replace \t with spaces (default tabsize 8)                |
"""

# 1. strip() / lstrip() / rstrip()
s = "   hello world   "
print(f"[{s.strip()}]")         # [hello world]
print(f"[{s.lstrip()}]")        # [hello world   ]
print(f"[{s.rstrip()}]")        # [   hello world]

# Removing specific characters (any combination of them, from the ends only)
print("###Title###".strip("#"))     # Title
print("www.site.com".lstrip("w."))  # site.com
print("data.csv\n".rstrip("\n"))    # data.csv

# 2. center()
print(f"[{'Menu'.center(10)}]")     # [   Menu   ]
print("Menu".center(10, "*"))       # ***Menu***

# 3. ljust() / rjust(): useful for table-like output
print("Name".ljust(10) + "|")       # Name      |
print("Price".rjust(10) + "|")      #      Price|
for item, price in [("Tea", 10), ("Coffee", 25)]:
    print(item.ljust(8, ".") + str(price).rjust(5))
# Tea.....   10
# Coffee..   25

# 4. zfill()
print("42".zfill(5))            # 00042
print("-42".zfill(5))           # -0042
print(str(7).zfill(3))          # 007   (e.g. roll numbers)

# 5. expandtabs()
t = "a\tb\tc"
print(t.expandtabs(4))          # a   b   c
print(t.expandtabs(10))         # a         b         c
