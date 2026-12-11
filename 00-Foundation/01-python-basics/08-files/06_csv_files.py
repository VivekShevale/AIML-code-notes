"""
Topic: CSV Files
----------------
CSV (Comma-Separated Values): a table stored as text. The first row is usually the header.

    name,branch,marks
    Yogesh,AIML,88

| Tool                       | Each row is a... |
|----------------------------|------------------|
| csv.reader(f)              | list             |
| csv.writer(f)              | list             |
| csv.DictReader(f)          | dict (header = keys) |
| csv.DictWriter(f, fields)  | dict             |

Always open CSV files with newline="" so blank lines do not appear between rows on Windows.
Every value read from a CSV is a str: convert numbers with int() / float().
"""

import csv
from pathlib import Path

BASE = Path(__file__).parent
SAMPLE = BASE / "data" / "sample.csv"
OUT = BASE / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)

# 1. csv.reader: each row is a list
with open(SAMPLE, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)               # first row
    print(header)                       # ['name', 'branch', 'marks']
    for row in reader:
        print(row)                      # ['Yogesh', 'AIML', '88'] ...

# 2. csv.DictReader: each row is a dict
with open(SAMPLE, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(rows[0])                          # {'name': 'Yogesh', 'branch': 'AIML', 'marks': '88'}
avg = sum(int(r["marks"]) for r in rows) / len(rows)
print(f"Average marks: {avg:.2f}")      # Average marks: 85.33

# 3. csv.writer: writerow() and writerows()
out_file = OUT / "results.csv"
with open(out_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "result"])
    writer.writerows([["Yogesh", "Pass"], ["Amit", "Pass"]])
print(out_file.read_text(encoding="utf-8"))
# name,result
# Yogesh,Pass
# Amit,Pass

# 4. csv.DictWriter: write dicts, header from fieldnames
toppers = OUT / "toppers.csv"
with open(toppers, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "marks"])
    writer.writeheader()
    for r in rows:
        if int(r["marks"]) >= 85:
            writer.writerow({"name": r["name"], "marks": r["marks"]})
print(toppers.read_text(encoding="utf-8"))
# name,marks
# Yogesh,88
# Priya,92

# 5. Other delimiters and values containing commas
tsv = OUT / "data.tsv"
with open(tsv, "w", newline="", encoding="utf-8") as f:
    csv.writer(f, delimiter="\t").writerow(["Pune, MH", "411001"])
print(tsv.read_text(encoding="utf-8"), end="")      # Pune, MH	411001
print(open(out_file, newline="").read().count("\n"), "lines in results.csv")   # 3
