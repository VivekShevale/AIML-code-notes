# 08. Files

## 📌 Topics Covered
- Types of files: text, binary, CSV, JSON, Excel, pickle, SQLite, log files
- `open()` and file modes: `r`, `w`, `a`, `rb`, `wb`, `r+`, `w+`, `a+`
- `read`, `readline`, `readlines`, `write`, `truncate`, `close`, `with`
- Binary files
- Serialization: `pickle` (`dump`, `dumps`, `load`, `loads`), `json`, `marshal`
- CSV reading and writing with the `csv` module
- The `os` module: `getcwd`, `listdir`, checking whether a path exists
- `pathlib`, reading `.env` files
- Practice: word/sentence counter, electricity-bill generator

## Files
| File | Covers |
|---|---|
| [01_open_and_modes.py](01_open_and_modes.py) | `open()`, every file mode, file pointer |
| [02_read_write_methods.py](02_read_write_methods.py) | `read`, `readline`, `readlines`, `write`, `writelines`, `seek`, `tell`, `truncate`, `close`, `with` |
| [03_binary_files.py](03_binary_files.py) | `rb` / `wb`, bytes, copying a file in chunks |
| [04_pickle.py](04_pickle.py) | `dump`, `dumps`, `load`, `loads` |
| [05_json_and_marshal.py](05_json_and_marshal.py) | `json.dump/dumps/load/loads`, `marshal` |
| [06_csv_files.py](06_csv_files.py) | `csv.reader`, `writer`, `DictReader`, `DictWriter` |
| [07_os_module.py](07_os_module.py) | `getcwd`, `listdir`, `path.exists`, `isdir`, `makedirs`, `remove` |
| [08_pathlib_and_env.py](08_pathlib_and_env.py) | `Path` operations, reading a `.env` file |
| [practice/word_sentence_counter.py](practice/word_sentence_counter.py) | Count lines, words, sentences, characters |
| [practice/electricity_bill_generator.py](practice/electricity_bill_generator.py) | Slab-based bills written to a file |

`data/` holds sample input files. Scripts write their output to `data/output/` (git-ignored).

## Types of Files
| Type | Extension | Read/write with |
|---|---|---|
| Text | `.txt`, `.py`, `.md` | `open()` in text mode |
| Binary | `.jpg`, `.png`, `.mp3`, `.pdf` | `open()` in `rb` / `wb` mode |
| CSV | `.csv` | `csv` module, pandas |
| JSON | `.json` | `json` module |
| Excel | `.xlsx` | `openpyxl`, pandas (external libs) |
| Pickle | `.pkl` | `pickle` module (Python objects) |
| SQLite | `.db`, `.sqlite` | `sqlite3` module |
| Log | `.log` | `logging` module, text mode |

## File Modes Compared
| Mode | Read | Write | Creates if missing | Truncates (erases) | Pointer starts at |
|---|---|---|---|---|---|
| `r` (default) | ✅ | ❌ | ❌ (FileNotFoundError) | ❌ | Start |
| `w` | ❌ | ✅ | ✅ | ✅ | Start |
| `a` | ❌ | ✅ | ✅ | ❌ | End |
| `rb` | ✅ (bytes) | ❌ | ❌ | ❌ | Start |
| `wb` | ❌ | ✅ (bytes) | ✅ | ✅ | Start |
| `r+` | ✅ | ✅ | ❌ | ❌ | Start |
| `w+` | ✅ | ✅ | ✅ | ✅ | Start |
| `a+` | ✅ | ✅ | ✅ | ❌ | End (writes always go to end) |
| `x` | ❌ | ✅ | ✅ only (FileExistsError if it exists) | – | Start |

Add `b` for binary (`rb+`, `ab`), `t` for text (default).

> Always use `with open(...) as f:`. It closes the file automatically, even if an error occurs.
