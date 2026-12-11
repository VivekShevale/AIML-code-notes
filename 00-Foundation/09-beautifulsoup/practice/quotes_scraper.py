"""
Practice: Quotes Scraper
------------------------
Problem: Scrape EVERY page of https://quotes.toscrape.com (a practice site) and collect
each quote's text, author and tags. Follow the "Next" button until there are no more pages.
Show a progress bar, wait politely between requests, save everything to a CSV file,
and print a summary:
- total number of quotes
- top 3 authors by number of quotes
- top 5 tags

Quote HTML on that site:
    <div class="quote">
      <span class="text">"The world as we have created it..."</span>
      <small class="author">Albert Einstein</small>
      <div class="tags"><a class="tag">change</a><a class="tag">thinking</a></div>
    </div>
Live data: values marked "e.g." may change if the site is updated.
"""

import csv
import time
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

try:
    from tqdm import tqdm
except ImportError:                     # fallback: no progress bar, same interface
    def tqdm(iterable=None, **kwargs):
        return _NoBar()

    class _NoBar:
        def update(self, n=1): pass
        def set_postfix(self, **kw): pass
        def close(self): pass

START_URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "AIML-code-notes-learning-bot/1.0 (educational scraping practice)"}
DELAY = 0.5                              # seconds between requests
OUTPUT = Path(__file__).parent.parent / "output"


def parse_quotes(soup):
    for q in soup.select("div.quote"):
        yield {
            "text": q.select_one("span.text").get_text(strip=True).strip("“”\""),
            "author": q.select_one("small.author").get_text(strip=True),
            "tags": [t.get_text(strip=True) for t in q.select("a.tag")],
        }


def scrape_all(start_url):
    quotes, url = [], start_url
    session = requests.Session()         # reuses the connection for every page
    session.headers.update(HEADERS)
    bar = tqdm(desc="Pages", unit="page")
    try:
        while url:
            response = session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "lxml")
            quotes.extend(parse_quotes(soup))
            bar.update(1)
            bar.set_postfix(quotes=len(quotes))
            next_link = soup.select_one("li.next > a")
            url = urljoin(url, next_link["href"]) if next_link else None
            if url:
                time.sleep(DELAY)
    finally:
        bar.close()                      # always close the bar, even if a request fails
    return quotes


def save_csv(quotes, path):
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        for q in quotes:
            writer.writerow({**q, "tags": ";".join(q["tags"])})


if __name__ == "__main__":
    try:
        quotes = scrape_all(START_URL)
    except requests.exceptions.RequestException as e:
        raise SystemExit(f"Could not reach the site (check your internet): {type(e).__name__}")

    csv_path = OUTPUT / "quotes.csv"
    save_csv(quotes, csv_path)

    authors = Counter(q["author"] for q in quotes)
    tags = Counter(tag for q in quotes for tag in q["tags"])

    print(f"\nTotal quotes: {len(quotes)}")         # e.g. Total quotes: 100
    print("Top 3 authors:")
    for name, count in authors.most_common(3):
        print(f"  {name:20} {count}")
    # e.g.   Albert Einstein      10
    # e.g.   J.K. Rowling         9
    # e.g.   Marilyn Monroe       7
    print("Top 5 tags:", [t for t, _ in tags.most_common(5)])
    # e.g. Top 5 tags: ['love', 'inspirational', 'life', 'humor', 'books']
    print("Saved to", csv_path.relative_to(Path(__file__).parent.parent))   # Saved to output\quotes.csv
