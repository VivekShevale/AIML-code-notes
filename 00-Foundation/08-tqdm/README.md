# tqdm

`tqdm` adds a **progress bar** to any loop with one word. It shows how far you are, speed and
time left: essential for long data processing, downloads and model training.

```python
from tqdm import tqdm

for row in tqdm(rows, desc="Cleaning"):
    clean(row)
# Cleaning: 100%|██████████| 1000/1000 [00:02<00:00, 480.5it/s]
```

```sh
pip install -r requirements.txt     # tqdm, requests, pandas
```

## 📌 Topics Covered
- Wrapping iterables: `tqdm(iterable)`, `trange(n)`, `desc`, `total`, `unit`, `unit_scale`, `leave`, `disable`
- Manual bars: `tqdm(total=...)`, `update()`, `set_description()`, `set_postfix()` (loss/accuracy)
- Printing without breaking the bar: `tqdm.write()`
- Nested bars (epochs × batches) with `position` and `leave`
- Pandas integration: `tqdm.pandas()` + `progress_apply()`
- Download progress with `requests` streaming
- Parallel work with progress: `thread_map`, `process_map`

## Files
| File | Covers |
|---|---|
| [01_basic_progress_bar.py](01_basic_progress_bar.py) | `tqdm()`, `trange()` and their main options |
| [02_manual_updates_postfix.py](02_manual_updates_postfix.py) | Manual updates, live loss/accuracy, `tqdm.write` |
| [03_nested_bars.py](03_nested_bars.py) | Epoch and batch bars together |
| [04_pandas_progress_apply.py](04_pandas_progress_apply.py) | Progress for `DataFrame.apply` |
| [05_downloads_and_concurrency.py](05_downloads_and_concurrency.py) | Byte-progress downloads, `thread_map`, `process_map` |

## Reading a Bar
```
Training: 45%|████▌     | 45/100 [00:09<00:11, 4.90it/s, loss=0.32]
   │       │       │       │       │     │       │          └ set_postfix values
   │       │       │       │       │     │       └ speed (iterations per second)
   │       │       │       │       │     └ estimated time left
   │       │       │       │       └ time elapsed
   │       │       │       └ done / total
   │       │       └ visual bar
   │       └ percentage
   └ desc
```

## Quick Reference
| Option | Meaning |
|---|---|
| `desc="Text"` | Label on the left |
| `total=n` | Total steps (needed when `len()` isn't available, e.g. generators) |
| `unit="file"` | Name of one step (`it` by default) |
| `unit_scale=True` | Show 1.2k / 3.4M instead of big numbers (use with `unit="B"` for bytes) |
| `leave=False` | Remove the bar when finished |
| `disable=True` | Hide the bar (e.g. when logging to a file or in production) |
| `position=1` | Line number for nested bars |
| `ncols=80` | Fixed bar width |
| `colour="green"` | Bar colour |

> Bars are written to **stderr**, so `print()` output (stdout) and the bar don't mix up.
> In Jupyter, use `from tqdm.auto import tqdm` for a nicer notebook widget.
