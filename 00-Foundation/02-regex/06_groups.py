r"""
Topic: Groups
-------------
(...)              capturing group: remember the matched part, numbered 1, 2, 3...
(?P<name>...)      named group: access by name instead of number
(?:...)            non-capturing group: group for OR / quantifiers without capturing
\1  (?P=name)      backreference: match the SAME text a group matched earlier

In sub(): use \1 or \g<name> in the replacement string.
"""

import re

# 1. Capturing groups
m = re.search(r"(\d{2})/(\d{2})/(\d{4})", "Date: 04/12/2026")
print(m.group(0))           # 04/12/2026  (whole match)
print(m.group(1))           # 04
print(m.group(2, 3))        # ('12', '2026')
print(m.groups())           # ('04', '12', '2026')
day, month, year = m.groups()

# 2. Named groups: self-documenting
m = re.search(r"(?P<day>\d{2})/(?P<month>\d{2})/(?P<year>\d{4})", "Date: 04/12/2026")
print(m.group("year"))      # 2026
print(m.groupdict())        # {'day': '04', 'month': '12', 'year': '2026'}

# 3. Groups with findall (list of tuples)
pairs = re.findall(r"(\w+)=(\d+)", "a=1, b=22, c=333")
print(pairs)                # [('a', '1'), ('b', '22'), ('c', '333')]
print(dict(pairs))          # {'a': '1', 'b': '22', 'c': '333'}

# 4. Non-capturing group (?:...): grouping only
print(re.findall(r"(?:Mr|Ms|Dr)\. (\w+)", "Mr. Shah and Dr. Mehta"))   # ['Shah', 'Mehta']
print(re.findall(r"(Mr|Ms|Dr)\. (\w+)", "Mr. Shah and Dr. Mehta"))     # [('Mr', 'Shah'), ('Dr', 'Mehta')]

# 5. Backreference \1: find repeated words
print(re.findall(r"\b(\w+) \1\b", "this is is a test test case"))   # ['is', 'test']
print(re.sub(r"\b(\w+) \1\b", r"\1", "this is is a test test case"))
# this is a test case

# 6. Named backreference (?P=name): matching quotes
print(re.search(r"(?P<q>['\"]).*?(?P=q)", "say 'hi' now").group())   # 'hi'

# 7. Groups in sub(): reorder text
print(re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\3-\2-\1", "04/12/2026"))   # 2026-12-04
print(re.sub(r"(?P<first>\w+) (?P<last>\w+)", r"\g<last> \g<first>", "Ramesh Kumar"))
# Kumar Rajesh

# 8. Optional group returns None when it didn't participate
m = re.match(r"(\d+)(\.\d+)?", "42")
print(m.groups())           # ('42', None)
