"""
Topic: HTML Tables to CSV / JSON
--------------------------------
Tables are the easiest data to scrape. Pattern:

    headers = [th.get_text(strip=True) for th in table.select("thead th")]
    rows    = [[td.get_text(strip=True) for td in tr.select("td")] for tr in table.select("tbody tr")]
    records = [dict(zip(headers, row)) for row in rows]      # list of dicts

Then save with csv.DictWriter or json.dump, or let pandas do it all:

    pd.read_html(StringIO(html))   -> list of DataFrames, one per <table> (needs lxml)

Output files go to an output/ folder next to this script.
"""

import csv
import json
from io import StringIO
from pathlib import Path

from bs4 import BeautifulSoup

BASE = Path(__file__).parent
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)

html = (BASE / "data" / "sample.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")
table = soup.select_one("table.marks")

# 1. Headers and rows
headers = [th.get_text(strip=True) for th in table.select("thead th")]
rows = [[td.get_text(strip=True) for td in tr.select("td")] for tr in table.select("tbody tr")]
print(headers)                  # ['Name', 'Python', 'ML', 'Grade']
print(rows[0])                  # ['Rajesh', '88', '79', 'A']

# 2. List of dicts, converting number columns to int
records = []
for row in rows:
    record = dict(zip(headers, row))
    record["Python"] = int(record["Python"])
    record["ML"] = int(record["ML"])
    record["Total"] = record["Python"] + record["ML"]       # derived column
    records.append(record)
print(records[2])               # {'Name': 'Ram', 'Python': 95, 'ML': 91, 'Grade': 'A+', 'Total': 186}

# 3. Save as CSV
csv_path = OUTPUT / "marks.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)
print(csv_path.read_text(encoding="utf-8").splitlines()[:2])
# ['Name,Python,ML,Grade,Total', 'Rajesh,88,79,A,167']

# 4. Save as JSON
json_path = OUTPUT / "marks.json"
json_path.write_text(json.dumps(records, indent=2), encoding="utf-8")
print(json.loads(json_path.read_text(encoding="utf-8"))[-1])
# {'Name': 'Yogesh', 'Python': 81, 'ML': 86, 'Grade': 'A', 'Total': 167}

# 5. Quick analysis on the scraped data
topper = max(records, key=lambda r: r["Total"])
print("Topper:", topper["Name"], topper["Total"])           # Topper: Ram 186
print("Average ML:", sum(r["ML"] for r in records) / len(records))   # Average ML: 75.8

# 6. A list (not a table) to JSON: the course cards
courses = [
    {"title": c.select_one(".title").text, "price": int(c["data-price"]), "level": c["data-level"]}
    for c in soup.select("div.card")
]
(OUTPUT / "courses.json").write_text(json.dumps(courses, indent=2), encoding="utf-8")
print(len(courses), "courses saved")                        # 3 courses saved

# 7. Shortcut: pandas.read_html reads every <table> into a DataFrame
try:
    import pandas as pd

    df = pd.read_html(StringIO(html))[0]        # first table on the page
    print(df.shape)                             # (5, 4)
    print(df.sort_values("Python", ascending=False).head(2).to_string(index=False))
    #   Name  Python  ML Grade
    #    Ram      95  91    A+
    # Rajesh      88  79     A
    df.to_csv(OUTPUT / "marks_pandas.csv", index=False)
except ImportError:
    print("pip install pandas lxml to use pd.read_html")
