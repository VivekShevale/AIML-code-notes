# Regex (Regular Expressions)

A **regular expression** is a pattern that describes text. Use it to **search, validate,
extract and replace** text: emails, phone numbers, dates, log lines, cleaning text for NLP.
Python's built-in module is `re`.

```python
import re
re.findall(r"\d+", "Order 12 costs 450 rupees")   # ['12', '450']
```

## 📌 Topics Covered
- What regex is, the `re` module, raw strings `r"..."`
- `re` functions: `search`, `match`, `fullmatch`, `findall`, `finditer`, `sub`, `subn`, `split`, `compile`, `escape`
- The Match object: `group`, `groups`, `start`, `end`, `span`
- Metacharacters: `.` `^` `$` `*` `+` `?` `{}` `[]` `\` `|` `()`
- Character classes: `\d \w \s \D \W \S \b \B`, sets, ranges, negation
- Quantifiers, greedy vs lazy matching
- Groups: capturing, named, non-capturing, backreferences
- Lookarounds: lookahead, lookbehind (positive and negative)
- Flags: `IGNORECASE`, `MULTILINE`, `DOTALL`, `VERBOSE`, `ASCII`
- Common real-world patterns: email, phone, URL, date, password, IP
- Practice: input validator, log parser, text cleaning for NLP

## Files
| File | Covers |
|---|---|
| [01_regex_basics.py](01_regex_basics.py) | `re` module, raw strings, first pattern, Match object |
| [02_re_functions.py](02_re_functions.py) | All `re` functions with examples |
| [03_metacharacters.py](03_metacharacters.py) | `. ^ $ * + ? {} [] \ \| ()` |
| [04_character_classes.py](04_character_classes.py) | `\d \w \s \b`, custom sets, ranges, negation |
| [05_quantifiers_greedy_lazy.py](05_quantifiers_greedy_lazy.py) | `* + ? {n,m}`, greedy vs lazy |
| [06_groups.py](06_groups.py) | Capturing, named, non-capturing groups, backreferences |
| [07_lookarounds.py](07_lookarounds.py) | `(?=)`, `(?!)`, `(?<=)`, `(?<!)` |
| [08_flags.py](08_flags.py) | All common flags + inline flags |
| [09_common_patterns.py](09_common_patterns.py) | Ready-to-use validation patterns |
| [practice/input_validator.py](practice/input_validator.py) | Validate a sign-up form |
| [practice/log_parser.py](practice/log_parser.py) | Extract fields from server logs |
| [practice/text_cleaning_nlp.py](practice/text_cleaning_nlp.py) | Clean raw text before feeding an ML model |

## Cheat Sheet

### Metacharacters
| Symbol | Meaning | Example | Matches |
|---|---|---|---|
| `.` | Any character except newline | `c.t` | cat, cut, c9t |
| `^` | Start of string | `^Hi` | **Hi** there |
| `$` | End of string | `end$` | the **end** |
| `*` | 0 or more | `ab*` | a, ab, abbb |
| `+` | 1 or more | `ab+` | ab, abbb |
| `?` | 0 or 1 (optional) | `colou?r` | color, colour |
| `{n}` `{n,m}` | Exactly n / n to m times | `\d{3}` | 123 |
| `[]` | Any one char in the set | `[aeiou]` | a, e... |
| `[^ ]` | Any char NOT in the set | `[^0-9]` | a, # |
| `\|` | OR | `cat\|dog` | cat, dog |
| `()` | Group | `(ab)+` | abab |
| `\` | Escape a special char | `\.` | . |

### Character Classes
| Class | Meaning | Same as |
|---|---|---|
| `\d` | Digit | `[0-9]` |
| `\D` | Non-digit | `[^0-9]` |
| `\w` | Word char | `[a-zA-Z0-9_]` |
| `\W` | Non-word char | `[^a-zA-Z0-9_]` |
| `\s` | Whitespace | `[ \t\n\r\f\v]` |
| `\S` | Non-whitespace | `[^ \t\n\r\f\v]` |
| `\b` | Word boundary | between `\w` and `\W` |
| `\B` | Not a word boundary | |

### Groups and Lookarounds
| Syntax | Meaning |
|---|---|
| `(abc)` | Capturing group |
| `(?P<name>abc)` | Named group |
| `(?:abc)` | Non-capturing group |
| `\1`, `(?P=name)` | Backreference |
| `X(?=Y)` | X followed by Y |
| `X(?!Y)` | X NOT followed by Y |
| `(?<=Y)X` | X preceded by Y |
| `(?<!Y)X` | X NOT preceded by Y |

### Flags
| Flag | Short | Effect |
|---|---|---|
| `re.IGNORECASE` | `re.I` | Case-insensitive |
| `re.MULTILINE` | `re.M` | `^` `$` match at every line |
| `re.DOTALL` | `re.S` | `.` also matches newline |
| `re.VERBOSE` | `re.X` | Allow spaces and comments in pattern |
| `re.ASCII` | `re.A` | `\w \d \s` match ASCII only |

> Test patterns live at **https://regex101.com** (choose the *Python* flavor).
