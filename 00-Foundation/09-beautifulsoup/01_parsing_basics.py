"""
Topic: Parsing Basics
---------------------
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html_text, "html.parser")

| Code                         | Gives                                              |
|------------------------------|----------------------------------------------------|
| soup.title                   | the first <title> tag                              |
| soup.h2                      | the FIRST <h2> tag anywhere (shortcut for find)    |
| tag.name                     | tag name: "h2"                                     |
| tag.text / tag.get_text()    | all text inside the tag (including children)       |
| tag.get_text(" ", strip=True)| text with a separator, whitespace trimmed          |
| tag.string                   | text only if the tag has ONE child string, else None |
| tag.attrs                    | dict of all attributes                             |
| tag["href"]                  | attribute value (KeyError if missing)              |
| tag.get("href", default)     | attribute value (None/default if missing)          |
| soup.prettify()              | nicely indented HTML string                        |
"""

from pathlib import Path

from bs4 import BeautifulSoup

html = (Path(__file__).parent / "data" / "sample.html").read_text(encoding="utf-8")

# 1. Create the soup
soup = BeautifulSoup(html, "html.parser")
print(type(soup).__name__)                  # BeautifulSoup

# 2. Access tags directly (returns the FIRST match)
print(soup.title)                           # <title>AI Academy - Courses</title>
print(soup.title.name)                      # title
print(soup.title.string)                    # AI Academy - Courses
print(soup.h1.text)                         # Popular Courses
print(soup.h2)                              # <h2 class="title">Python Basics</h2>

# 3. Nested shortcut: first <a> inside the first <nav>
print(soup.nav.a)                           # <a class="nav-link active" href="/">Home</a>

# 4. .text vs .get_text() vs .string
intro = soup.find("p", class_="intro")
print(intro.text)                           # Learn Python, ML and LLMs step by step.
print(intro.string)                         # None   (the <p> has several children: text + <b> tags)
print(intro.b.string)                       # Python

card = soup.find("div", class_="card")
print(repr(card.text[:30]))                 # '\nPython Basics\nBy Rajesh Kumar'  (keeps the newlines)
print(card.get_text(strip=True))            # Python BasicsBy Rajesh KumarRs. 499View course
print(card.get_text(" | ", strip=True))     # Python Basics | By Rajesh Kumar | Rs. 499 | View course

# 5. Attributes
print(card.attrs)
# {'class': ['card', 'featured'], 'id': 'course-101', 'data-level': 'beginner', 'data-price': '499'}
print(card["id"])                           # course-101
print(card["class"])                        # ['card', 'featured']   (class is always a LIST)
print(card["data-price"])                   # 499   (attribute values are strings)
print(card.get("title"))                    # None
print(card.get("title", "no title"))        # no title
try:
    card["title"]
except KeyError as e:
    print("KeyError:", e)                   # KeyError: 'title'

img = soup.img
print(img["src"], img["alt"], int(img["width"]))   # /images/banner.png AI Academy banner 600

# 6. Checking whether something exists before using it
video = soup.find("video")
print(video)                                # None
if video is None:
    print("No video on this page")          # No video on this page

# 7. prettify(): readable HTML (first 3 lines of the nav)
print("\n".join(soup.nav.prettify().splitlines()[:3]))
# <nav class="main-nav">
#  <a class="nav-link active" href="/">
#   Home

# 8. Parsing a small HTML string directly, and using the lxml parser
mini = BeautifulSoup("<ul><li>AI</li><li>ML</li></ul>", "lxml")
print([li.text for li in mini.find_all("li")])     # ['AI', 'ML']

# 9. Broken HTML is fixed automatically
broken = BeautifulSoup("<p>Hello <b>Ram", "html.parser")
print(broken)                               # <p>Hello <b>Ram</b></p>
