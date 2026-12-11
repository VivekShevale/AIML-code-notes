# BeautifulSoup (Web Scraping)

**BeautifulSoup** (`bs4`) turns an HTML page into a Python object you can search, so you can
pull out text, links, prices, tables... It doesn't download pages itself: use **requests**
to fetch the HTML, then BeautifulSoup to parse it.

```python
import requests
from bs4 import BeautifulSoup

html = requests.get("https://books.toscrape.com", timeout=10).text
soup = BeautifulSoup(html, "html.parser")
print(soup.title.get_text())          # All products | Books to Scrape - Sandbox
```

```sh
pip install -r requirements.txt       # beautifulsoup4, lxml, requests, tqdm, pandas
```

## 📌 Topics Covered
- HTML basics: tags, attributes, `class` / `id`, the DOM tree
- Parsing: `BeautifulSoup(html, parser)`, tags, `.text` / `.get_text()`, `.string`, attributes, `prettify()`
- Searching: `find`, `find_all` by tag, class, id, attributes, `data-*`, text, regex, functions
- CSS selectors: `select`, `select_one`
- Navigating the tree: parents, children, siblings, next / previous elements
- Live scraping with `requests`: User-Agent, timeouts, pagination, polite delays
- HTML tables → list of dicts → CSV / JSON, and `pandas.read_html`
- Scraping ethics and legal checklist

## Files
| File | Covers |
|---|---|
| [data/sample.html](data/sample.html) | Offline practice page used by lessons 01–04 and 06 |
| [01_parsing_basics.py](01_parsing_basics.py) | Create a soup, tags, text, attributes |
| [02_find_and_find_all.py](02_find_and_find_all.py) | Search by tag, class, id, attributes, text, regex, function |
| [03_css_selectors.py](03_css_selectors.py) | `select()` / `select_one()` with CSS syntax |
| [04_navigating_the_tree.py](04_navigating_the_tree.py) | Move up, down and sideways in the tree |
| [05_scraping_a_live_site.py](05_scraping_a_live_site.py) | Scrape books.toscrape.com with pagination |
| [06_tables_to_csv_json.py](06_tables_to_csv_json.py) | HTML table → CSV / JSON / pandas |
| [practice/quotes_scraper.py](practice/quotes_scraper.py) | Scrape every page of quotes.toscrape.com to CSV |

## HTML Basics
```html
<div class="card featured" id="course-101" data-level="beginner">
     │      │                  │               └─ custom data-* attribute
     │      │                  └─ id: unique on the page
     │      └─ class: can be shared, can have several (space-separated)
     └─ tag name
  <h2 class="title">Python Basics</h2>      ← child tag, its text is "Python Basics"
  <a href="/courses/python-basics">View</a> ← link: the URL is in the href attribute
</div>
```

The page is a **tree** (DOM). Each tag has a parent, can have children, and has siblings:
```
html
├── head
│   └── title
└── body
    ├── header ── nav ── a, a, a          (a's are siblings)
    ├── main
    │   ├── h1
    │   └── div.course-list ── div.card ── h2, p, span, a
    └── footer
```

## Parsers
| Parser | Install | Speed | Notes |
|---|---|---|---|
| `"html.parser"` | built in | medium | No extra install. Good default |
| `"lxml"` | `pip install lxml` | **fastest** | Use for big pages / many pages |
| `"html5lib"` | `pip install html5lib` | slowest | Fixes broken HTML exactly like a browser |

## find vs select Cheat Sheet
| Goal | `find` / `find_all` | `select` / `select_one` (CSS) |
|---|---|---|
| First `<h2>` | `soup.find("h2")` | `soup.select_one("h2")` |
| All links | `soup.find_all("a")` | `soup.select("a")` |
| By class | `soup.find_all(class_="card")` | `soup.select(".card")` |
| By id | `soup.find(id="results")` | `soup.select_one("#results")` |
| By attribute | `soup.find_all(attrs={"data-level": "advanced"})` | `soup.select('[data-level="advanced"]')` |
| Tag inside tag | `card.find("span", class_="price")` | `soup.select(".card .price")` |
| Direct child only | `tag.find_all("a", recursive=False)` | `soup.select("nav > a")` |
| Attribute starts with | `find_all(href=re.compile("^https"))` | `soup.select('a[href^="https"]')` |
| Get text / attribute | `tag.get_text(strip=True)`, `tag.get("href")` | same |

## Scraping Ethics and Legal Checklist
- ✅ **Prefer an official API** if the site has one: it's faster, stable and allowed.
- ✅ Read **`robots.txt`** (`https://site.com/robots.txt`) and respect `Disallow` rules.
- ✅ Read the site's **Terms of Service**. Some sites forbid scraping.
- ✅ **Go slowly**: add `time.sleep()` between requests. Never flood a server.
- ✅ Send an honest **User-Agent** that says who you are.
- ✅ Always set a **timeout** and handle errors.
- ✅ Cache pages you've already downloaded instead of fetching them again.
- ❌ Don't scrape **personal data** (emails, phone numbers, profiles) or content behind a login.
- ❌ Don't republish copyrighted content.
- 🧪 Practise on sites built for it: `books.toscrape.com`, `quotes.toscrape.com`.

> Pages built by JavaScript (content loads after the page opens) don't contain the data in the
> HTML that `requests` gets. For those, look for the JSON API in the browser's Network tab, or use Selenium / Playwright.
