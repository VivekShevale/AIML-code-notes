"""
Topic: Scraping a Live Site (requests + BeautifulSoup)
------------------------------------------------------
Site: https://books.toscrape.com (a sandbox made for scraping practice).

Steps:
1. Download the page with requests (timeout + honest User-Agent)
2. response.raise_for_status() to stop on 404/500
3. Parse with BeautifulSoup and pick out fields with selectors
4. Find the "next" link, build the full URL with urljoin, repeat
5. time.sleep() between pages so you don't overload the server

Book card HTML on that site:
    <article class="product_pod">
      <p class="star-rating Three"></p>
      <h3><a href="catalogue/..." title="A Light in the Attic">A Light in the ...</a></h3>
      <p class="price_color">£51.77</p>
      <p class="instock availability"> In stock </p>
    </article>
Live data: values marked "e.g." may change if the site is updated.
"""

import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

START_URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "AIML-code-notes-learning-bot/1.0 (educational scraping practice)"}
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def fetch(url: str) -> BeautifulSoup:
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"             # site is UTF-8; makes '£' decode correctly
    return BeautifulSoup(response.text, "lxml")


def parse_books(soup: BeautifulSoup, page_url: str) -> list[dict]:
    books = []
    for card in soup.select("article.product_pod"):
        link = card.select_one("h3 a")
        rating_word = card.select_one("p.star-rating")["class"][1]   # e.g. ['star-rating', 'Three']
        books.append({
            "title": link["title"],                                   # full title (link text is cut)
            "price": float(card.select_one(".price_color").text.lstrip("£Â")),
            "rating": RATINGS.get(rating_word, 0),
            "in_stock": "In stock" in card.select_one(".availability").text,
            "url": urljoin(page_url, link["href"]),                   # relative -> absolute URL
        })
    return books


def scrape(start_url: str, max_pages: int = 2) -> list[dict]:
    all_books, url, page = [], start_url, 1
    while url and page <= max_pages:
        print(f"Page {page}: {url}")
        soup = fetch(url)
        all_books.extend(parse_books(soup, url))
        next_link = soup.select_one("li.next > a")                     # None on the last page
        url = urljoin(url, next_link["href"]) if next_link else None
        page += 1
        if url:
            time.sleep(1)                                              # be polite
    return all_books


if __name__ == "__main__":
    try:
        # 1. Single page: title of the site
        soup = fetch(START_URL)
        print(soup.title.get_text(strip=True))      # All products | Books to Scrape - Sandbox

        # 2. Two pages with pagination
        books = scrape(START_URL, max_pages=2)
        # Page 1: https://books.toscrape.com/
        # Page 2: https://books.toscrape.com/catalogue/page-2.html
        print("Books scraped:", len(books))          # Books scraped: 40

        # 3. Look at the data
        print(books[0])
        # e.g. {'title': 'A Light in the Attic', 'price': 51.77, 'rating': 3, 'in_stock': True,
        #       'url': 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'}

        # 4. Simple analysis
        five_star = [b["title"] for b in books if b["rating"] == 5]
        cheapest = min(books, key=lambda b: b["price"])
        avg_price = sum(b["price"] for b in books) / len(books)
        print("5-star books:", len(five_star))       # e.g. 5-star books: 10
        print(f"Cheapest: {cheapest['title']} (£{cheapest['price']})")   # e.g. Cheapest: In Her Wake (£12.84)
        print(f"Average price: £{avg_price:.2f}")    # e.g. Average price: £34.96

    except requests.exceptions.ConnectionError:
        print("No internet connection (or the site is down). Try again later.")
    except requests.exceptions.Timeout:
        print("The site took too long to respond.")
    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e)
