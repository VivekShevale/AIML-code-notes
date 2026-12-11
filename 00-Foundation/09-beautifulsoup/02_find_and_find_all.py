"""
Topic: find() and find_all()
----------------------------
    tag  = soup.find(name, attrs, string=..., **kwargs)       # FIRST match or None
    tags = soup.find_all(name, attrs, string=..., limit=n)    # LIST of all matches ([] if none)

| Search by            | Example                                            |
|----------------------|----------------------------------------------------|
| tag name             | find_all("a")                                      |
| several tag names    | find_all(["h1", "h2"])                             |
| class                | find_all(class_="card")   (class_ because class is a Python keyword) |
| id                   | find(id="course-201")                              |
| any attribute        | find_all(href="/courses")                          |
| attrs dict           | find_all(attrs={"data-level": "advanced"})         |
| text                 | find_all(string="Machine Learning")                |
| regex                | find_all(href=re.compile(r"^https"))               |
| a function           | find_all(lambda tag: tag.has_attr("data-price"))   |
| only first n         | find_all("a", limit=2)                             |
| direct children only | find_all("a", recursive=False)                     |

You can call find/find_all on ANY tag, not only on soup, to search inside it.
"""

import re
from pathlib import Path

from bs4 import BeautifulSoup

html = (Path(__file__).parent / "data" / "sample.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# 1. find vs find_all
print(soup.find("h2").text)                         # Python Basics
print(len(soup.find_all("h2")))                     # 5
print(soup.find("video"), soup.find_all("video"))   # None []

# 2. Several tag names at once
print([t.text for t in soup.find_all(["h1", "h2"], limit=3)])
# ['Popular Courses', 'Python Basics', 'Machine Learning']

# 3. By class: matches if the tag has that class among others
cards = soup.find_all("div", class_="card")
print(len(cards))                                   # 3
print(soup.find("div", class_="featured")["id"])    # course-101

# 4. By id
ml = soup.find(id="course-201")
print(ml.find("h2").text, "-", ml.find("span", class_="price").text)   # Machine Learning - Rs. 999

# 5. By attributes, including data-* attributes (they contain "-", so use attrs={...})
print(soup.find("div", attrs={"data-level": "advanced"}).h2.text)     # Building LLM Apps
print([a["href"] for a in soup.find_all("a", class_="btn")])
# ['/courses/python-basics', '/courses/machine-learning', 'https://partner.example.com/llm-apps']

# 6. By text
print(soup.find("h2", string="Machine Learning"))   # <h2 class="title">Machine Learning</h2>
print(soup.find_all(string=re.compile("Kumar")))   # ['By Rajesh Kumar', 'By Suresh Kumar', 'By Ramesh Kumar']

# 7. Regex on attributes: external links only
for a in soup.find_all("a", href=re.compile(r"^https?://")):
    print(" ", a.text, "->", a["href"])
#   Blog -> https://blog.example.com
#   View course -> https://partner.example.com/llm-apps

# 8. A function as the filter: any tag that has a data-price attribute
priced = soup.find_all(lambda tag: tag.has_attr("data-price"))
print([(t["id"], int(t["data-price"])) for t in priced])
# [('course-101', 499), ('course-201', 999), ('course-301', 1499)]

# A function on an attribute value: courses cheaper than 1000
cheap = soup.find_all("div", attrs={"data-price": lambda p: p and int(p) < 1000})
print([c.h2.text for c in cheap])                   # ['Python Basics', 'Machine Learning']

# 9. limit and recursive=False
print(len(soup.find_all("a", limit=2)))             # 2
syllabus = soup.find("ul", class_="syllabus")
print(len(syllabus.find_all("li")))                 # 6   (all levels)
print(len(syllabus.find_all("li", recursive=False)))    # 2   (top level only)

# 10. Putting it together: a list of dicts, one per course
courses = []
for card in soup.find_all("div", class_="card"):
    courses.append({
        "title": card.find("h2", class_="title").get_text(strip=True),
        "teacher": card.find("p", class_="teacher").get_text(strip=True).removeprefix("By "),
        "price": int(card["data-price"]),
        "level": card["data-level"],
    })
for c in courses:
    print(c)
# {'title': 'Python Basics', 'teacher': 'Rajesh Kumar', 'price': 499, 'level': 'beginner'}
# {'title': 'Machine Learning', 'teacher': 'Suresh Kumar', 'price': 999, 'level': 'intermediate'}
# {'title': 'Building LLM Apps', 'teacher': 'Ramesh Kumar', 'price': 1499, 'level': 'advanced'}
