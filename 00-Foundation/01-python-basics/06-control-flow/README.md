# 06. Control Flow

## 📌 Topics Covered
- `if`, `if-else`, `elif`, nested `if`
- `for` loops over lists and strings, `range()`, `else` in `for` loops
- `while` loops, `else` in `while` loops
- `break`, `continue`, `pass`
- `enumerate()`, `zip()` in loops
- Practice: logical and pattern programs

## Files
| File | Covers |
|---|---|
| [01_conditionals.py](01_conditionals.py) | `if`, `if-else`, `elif`, nested `if`, ternary, `match` |
| [02_for_loops.py](02_for_loops.py) | Looping lists/strings/dicts, `range()`, nested loops, `for-else` |
| [03_while_loops.py](03_while_loops.py) | `while`, infinite loop with `break`, `while-else` |
| [04_break_continue_pass.py](04_break_continue_pass.py) | Loop control statements |
| [05_enumerate_zip.py](05_enumerate_zip.py) | Index + value, looping several lists together |
| [practice/logical_programs.py](practice/logical_programs.py) | Even/odd, prime, palindrome, factorial, Fibonacci, Armstrong, leap year, sum of digits... |
| [practice/pattern_programs.py](practice/pattern_programs.py) | Star, number, alphabet, pyramid and diamond patterns |

## Quick Reference: range()
| Call | Produces |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(2, 6)` | 2, 3, 4, 5 |
| `range(1, 10, 2)` | 1, 3, 5, 7, 9 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

## Quick Reference: Loop Control
| Statement | Effect |
|---|---|
| `break` | Exit the loop immediately (the loop's `else` is skipped) |
| `continue` | Skip the rest of this iteration, go to the next |
| `pass` | Do nothing (placeholder for an empty block) |
| `else` on a loop | Runs only if the loop finished **without** `break` |
