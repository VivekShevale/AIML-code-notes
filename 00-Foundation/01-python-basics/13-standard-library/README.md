# 13. Useful Standard Library

Built-in modules (no `pip install` needed) you'll use constantly in data and AI code.

## 📌 Topics Covered
- Iterators vs iterables: `iter()`, `next()`, `StopIteration`, custom iterator
- `collections`: `Counter`, `defaultdict`, `deque`, `namedtuple`
- `itertools`: infinite, terminating and combinatoric iterators
- `datetime`: dates, times, `timedelta`, formatting and parsing, time zones
- `math`: constants, rounding, power/log, trigonometry, `gcd`, `factorial`
- `random`: random numbers, choices, shuffle, sampling, seeds
- `statistics`: mean, median, mode, variance, standard deviation

## Files
| File | Covers |
|---|---|
| [01_iterators_vs_iterables.py](01_iterators_vs_iterables.py) | How `for` works under the hood, custom iterator |
| [02_counter.py](02_counter.py) | Counting items, `most_common`, Counter arithmetic |
| [03_defaultdict.py](03_defaultdict.py) | Dict with automatic default values, grouping |
| [04_deque.py](04_deque.py) | Fast double-ended queue, `maxlen`, `rotate` |
| [05_namedtuple.py](05_namedtuple.py) | Tuples with named fields |
| [06_itertools.py](06_itertools.py) | `count`, `cycle`, `chain`, `islice`, `groupby`, `product`, `permutations`, `combinations`... |
| [07_datetime.py](07_datetime.py) | `date`, `time`, `datetime`, `timedelta`, `strftime` / `strptime`, time zones |
| [08_math.py](08_math.py) | The `math` module |
| [09_random.py](09_random.py) | The `random` module |
| [10_statistics.py](10_statistics.py) | The `statistics` module |

## Quick Reference: Which collection?
| Need | Use |
|---|---|
| Count how often each item appears | `Counter` |
| Dict where missing keys get a default (list, int...) | `defaultdict` |
| Add/remove from BOTH ends quickly, or keep "last N" items | `deque` |
| Lightweight read-only record with named fields | `namedtuple` (or `@dataclass(frozen=True)`) |

## Quick Reference: strftime codes
| Code | Meaning | Example |
|---|---|---|
| `%d` / `%m` / `%Y` | Day / month / 4-digit year | 04 / 12 / 2026 |
| `%H` / `%I` / `%M` / `%S` | Hour (24h) / hour (12h) / minute / second | 14 / 02 / 30 / 05 |
| `%p` | AM/PM | PM |
| `%A` / `%a` | Weekday full / short | Friday / Fri |
| `%B` / `%b` | Month full / short | December / Dec |
