"""
Topic: CSS Selectors with select() and select_one()
---------------------------------------------------
    soup.select("css selector")       # LIST of all matches
    soup.select_one("css selector")   # FIRST match or None

| Selector               | Matches                                         |
|------------------------|-------------------------------------------------|
| h2                     | all <h2> tags                                   |
| .card                  | class="card"                                    |
| .card.featured         | tags with BOTH classes                          |
| #results               | id="results"                                    |
| div.card               | <div> with class card                           |
| .card .price           | .price ANYWHERE inside .card (descendant)       |
| nav > a                | <a> that is a DIRECT child of <nav>             |
| h1 + p                 | <p> right after an <h1>                         |
| [href]                 | has an href attribute                           |
| [data-level="advanced"]| attribute equals value                          |
| a[href^="https"]       | attribute starts with                           |
| a[href$=".png"]        | attribute ends with                             |
| a[href*="course"]      | attribute contains                              |
| tr:nth-of-type(2)      | 2nd <tr> among its siblings                     |
| li:first-child         | first child                                     |
| h1, h2                 | either (comma = OR)                             |
| p:-soup-contains("Kumar") | tag whose text contains "Kumar" (bs4 extension) |

Tip: in Chrome/Edge, right-click an element → Inspect → right-click the HTML → Copy → Copy selector.
"""

from pathlib import Path

from bs4 import BeautifulSoup

html = (Path(__file__).parent / "data" / "sample.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

# 1. Tag, class and id
print(len(soup.select("h2")))                           # 5
print([t.text for t in soup.select(".title")])          # ['Python Basics', 'Machine Learning', 'Building LLM Apps']
print(soup.select_one("#results").text)                 # Exam Results
print(soup.select_one(".card.featured")["id"])          # course-101

# 2. Descendant (space) and direct child (>)
print([p.text for p in soup.select(".card .price")])    # ['Rs. 499', 'Rs. 999', 'Rs. 1499']
print([a.text for a in soup.select("nav > a")])         # ['Home', 'Courses', 'Blog']
print(len(soup.select("ul.syllabus > li")))             # 2   (top-level items only)
print(len(soup.select("ul.syllabus li")))               # 6   (all levels)

# 3. Next sibling (+)
print(soup.select_one("h1 + p").get_text(strip=True))   # LearnPython,MLandLLMsstep by step.  (words glued!)
print(soup.select_one("h1 + p").get_text(" ", strip=True))   # Learn Python , ML and LLMs step by step.  (separator fixes it)

# 4. Attribute selectors
print(soup.select_one('[data-level="advanced"] h2').text)    # Building LLM Apps
print([a["href"] for a in soup.select('a[href^="https"]')])
# ['https://blog.example.com', 'https://partner.example.com/llm-apps']
print(soup.select_one('img[src$=".png"]')["alt"])        # AI Academy banner
print(len(soup.select('a[href*="courses"]')))            # 3
print(soup.select_one('a[href^="mailto:"]').text)        # info@example.com

# 5. Position: nth-of-type, first-child, last-child
rows = soup.select("table.marks tbody tr")
print(len(rows))                                         # 5
print(soup.select_one("tbody tr:nth-of-type(3) td").text)    # Ram
print(soup.select_one("tbody tr:last-child td").text)        # Yogesh
print([td.text for td in soup.select("tbody td:nth-of-type(2)")])   # ['88', '72', '95', '60', '81']  (Python column)

# 6. Several selectors at once (comma = OR), results in document order
print([t.name for t in soup.select("h1, img, table")])   # ['h1', 'img', 'table']

# 7. Text match (bs4 extension)
print([p.text for p in soup.select('p.teacher:-soup-contains("Suresh")')])   # ['By Suresh Kumar']

# 8. select inside a tag + select_one returns None when nothing matches
for card in soup.select("div.card"):
    title = card.select_one("h2").text
    badge = "★" if card.select_one(".external") else " "
    print(f"  {badge} {title:20} {card.select_one('.price').text}")
#     Python Basics        Rs. 499
#     Machine Learning     Rs. 999
#   ★ Building LLM Apps    Rs. 1499
print(soup.select_one(".does-not-exist"))                # None

# 9. Table → rows of values with selectors
for row in soup.select("table.marks tbody tr")[:2]:
    print([td.text for td in row.select("td")])
# ['Rajesh', '88', '79', 'A']
# ['Ramesh', '72', '65', 'B']
