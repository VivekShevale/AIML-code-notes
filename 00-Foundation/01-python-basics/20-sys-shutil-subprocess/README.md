# 20. sys, shutil and subprocess

Three standard-library modules for writing **scripts and automation**: talk to the Python
interpreter (`sys`), manage files and folders (`shutil`), and run other programs (`subprocess`).

## 📌 Topics Covered
- `sys`: command-line arguments, `sys.path`, version/platform, exit codes, stdout/stderr, object sizes, recursion limit
- `shutil`: copy files and folders, move, delete trees, zip/unzip archives, disk usage, find programs
- `subprocess`: run commands, capture output, return codes, errors, timeouts, sending input, why `shell=True` is dangerous
- Practice: a backup script that zips a folder into a timestamped archive

## Files
| File | Covers |
|---|---|
| [01_sys_module.py](01_sys_module.py) | `argv`, `path`, `version`, `platform`, `exit`, `stdout`/`stderr`, `getsizeof` |
| [02_shutil_module.py](02_shutil_module.py) | `copy`, `copy2`, `copytree`, `move`, `rmtree`, `make_archive`, `unpack_archive`, `disk_usage`, `which` |
| [03_subprocess_module.py](03_subprocess_module.py) | `run`, `capture_output`, `check`, `timeout`, `input`, command injection |
| [practice/backup_script.py](practice/backup_script.py) | Zip a folder with a timestamp, report the size |

All examples work on Windows and Linux. Files are created inside a temporary folder,
so running them leaves nothing behind.

## Quick Reference: sys
| Code | Gives |
|---|---|
| `sys.argv` | list of command-line arguments (`argv[0]` = script name) |
| `sys.path` | folders Python searches for imports |
| `sys.version`, `sys.version_info` | Python version |
| `sys.platform` | `win32`, `linux`, `darwin` |
| `sys.executable` | path to the running Python |
| `sys.exit(code)` | stop the program (0 = success, non-zero = error) |
| `sys.stdout`, `sys.stderr` | normal output / error output streams |
| `sys.getsizeof(obj)` | memory size of an object in bytes |

## Quick Reference: shutil vs os vs pathlib
| Task | Use |
|---|---|
| Copy a file | `shutil.copy` (data) / `shutil.copy2` (data + timestamps) |
| Copy a whole folder | `shutil.copytree` |
| Move / rename | `shutil.move` (works across drives) |
| Delete a folder with contents | `shutil.rmtree` (careful: no recycle bin!) |
| Delete one file / empty folder | `Path.unlink()` / `Path.rmdir()` |
| Zip / unzip | `shutil.make_archive` / `shutil.unpack_archive` |

## Quick Reference: subprocess.run
| Argument | Effect |
|---|---|
| `["git", "status"]` | command as a **list** (safe, no shell) |
| `capture_output=True` | collect stdout/stderr instead of printing |
| `text=True` | get `str` instead of `bytes` |
| `check=True` | raise `CalledProcessError` if the return code is not 0 |
| `timeout=5` | raise `TimeoutExpired` after 5 seconds |
| `input="..."` | send text to the program's stdin |
| `cwd="folder"` | run inside another folder |

> **Never** build a command string from user input with `shell=True`: a value like
> `notes.txt & del *.*` would run a second command (command injection). Pass a list instead.
