# 14. Threading vs Multiprocessing (Basics)

## 📌 Topics Covered
- Concurrency vs parallelism, I/O-bound vs CPU-bound tasks
- The GIL (Global Interpreter Lock) and why it matters
- `threading`: `Thread`, `start`, `join`, arguments, daemon threads, `Lock` and race conditions
- `multiprocessing`: `Process`, `Pool`, `Queue`, the `if __name__ == "__main__":` rule
- `concurrent.futures`: `ThreadPoolExecutor` vs `ProcessPoolExecutor`, timing comparison

## Files
| File | Covers |
|---|---|
| [01_threading_basics.py](01_threading_basics.py) | Threads for I/O-bound work, race condition + `Lock` |
| [02_multiprocessing_basics.py](02_multiprocessing_basics.py) | Processes for CPU-bound work, `Pool`, `Queue` |
| [03_threads_vs_processes.py](03_threads_vs_processes.py) | Side-by-side timing with `concurrent.futures` |

## Key Ideas
- **Concurrency**: many tasks make progress by taking turns (one cook, many dishes).
- **Parallelism**: many tasks run at the SAME time on different CPU cores (many cooks).
- **I/O-bound**: mostly waiting (API calls, downloads, file/DB reads).
- **CPU-bound**: mostly computing (math loops, image processing, feature engineering).
- **GIL**: in CPython only ONE thread runs Python bytecode at a time. Threads still help
  for I/O (the GIL is released while waiting) but NOT for CPU-heavy Python code.

## Threading vs Multiprocessing
| | `threading` | `multiprocessing` |
|---|---|---|
| Unit | Thread (inside one process) | Separate process |
| Memory | Shared (easy to share data, needs locks) | Separate (data copied/pickled) |
| GIL | Shared, one thread runs Python at a time | Each process has its own GIL |
| Best for | **I/O-bound** tasks | **CPU-bound** tasks |
| Start-up cost | Low | Higher |
| Real parallelism for Python code | No | Yes |

## Which to use?
| Task | Use |
|---|---|
| Call 100 APIs / download files / query DB | `ThreadPoolExecutor` (or `asyncio`, section 12) |
| Heavy number crunching in pure Python | `ProcessPoolExecutor` |
| NumPy / PyTorch heavy math | Usually neither: these libraries already use multiple cores in C |

> On Windows (and macOS), multiprocessing code MUST be inside `if __name__ == "__main__":`
> because each child process re-imports your script.
