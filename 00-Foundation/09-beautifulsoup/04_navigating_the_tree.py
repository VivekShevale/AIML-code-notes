"""
Topic: Navigating the Tree
--------------------------
From any tag you can move UP, DOWN and SIDEWAYS:

| Direction | Attribute / method                       | Gives                                   |
|-----------|------------------------------------------|-----------------------------------------|
| Up        | .parent / .parents                       | containing tag / all ancestors          |
| Up        | .find_parent("div") / .find_parents()    | nearest ancestor that matches           |
| Down      | .contents                                | LIST of direct children (incl. text)    |
| Down      | .children                                | ITERATOR over direct children           |
| Down      | .descendants                             | every nested tag and string             |
| Sideways  | .next_sibling / .previous_sibling        | next/previous node (often "\n" text!)   |
| Sideways  | .find_next_sibling("td")                 | next sibling TAG that matches           |
| Sideways  | .find_next_siblings() / find_previous_sibling() | all next / previous sibling tags |
| Document  | .find_next("h2") / .find_previous("h2")  | next/previous match anywhere after/before |

Whitespace between tags becomes text nodes ("\n  "), so prefer the find_* versions,
which skip them and return tags only.
"""

from pathlib import Path

from bs4 import BeautifulSoup, Tag

html = (Path(__file__).parent / "data" / "sample.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

price = soup.find("span", class_="price")                # first price: Rs. 499

# 1. Going UP: parent and parents
print(price.parent.name, price.parent["id"])             # div course-101
print([p.name for p in price.parents])                   # ['div', 'div', 'main', 'body', 'html', '[document]']

# find_parent: jump to the nearest matching ancestor (very common in scraping)
cell = soup.find("td", string="Ram")
print(cell.find_parent("tr").get_text(" ", strip=True))  # Ram 95 91 A+
print(price.find_parent("main")["id"])                   # content

# 2. Going DOWN: contents, children, descendants
nav = soup.nav
print(len(nav.contents))                                 # 7  (3 <a> tags + 4 whitespace strings)
print([c.name for c in nav.children if isinstance(c, Tag)])   # ['a', 'a', 'a']
print(len(nav.find_all(True, recursive=False)))          # 3  (tags only, no whitespace)

syllabus = soup.find("ul", class_="syllabus")
leaf_items = [li.get_text(strip=True) for li in syllabus.descendants
              if isinstance(li, Tag) and li.name == "li" and not li.find("ul")]
print(leaf_items)                                        # ['Variables', 'Functions', 'Regression', 'Classification']

# Nested list -> dict {topic: [subtopics]}
outline = {}
for li in syllabus.find_all("li", recursive=False):
    topic = li.find(string=True, recursive=False).strip()   # the li's own text, not its children
    outline[topic] = [sub.text for sub in li.find_all("li")]
print(outline)
# {'Python': ['Variables', 'Functions'], 'Machine Learning': ['Regression', 'Classification']}

# 3. Going SIDEWAYS: siblings
first_link = soup.nav.a
print(repr(first_link.next_sibling))                     # '\n'   (whitespace text node!)
print(first_link.find_next_sibling("a").text)            # Courses
print([a.text for a in first_link.find_next_siblings("a")])   # ['Courses', 'Blog']

name_cell = soup.find("td", string="Suresh")
print([td.text for td in name_cell.find_next_siblings("td")])  # ['60', '58', 'C']
print(name_cell.find_parent("tr").find_previous_sibling("tr").td.text)   # Ram

# 4. Document order: find_next / find_previous (not limited to siblings)
results_heading = soup.find("h2", id="results")
print(results_heading.find_next("table")["class"])       # ['marks']
print(results_heading.find_next("h2").text)              # Syllabus
print(results_heading.find_previous("h2").text)          # Building LLM Apps

# 5. Practical: a label followed by its value
teacher = soup.find("p", string="By Suresh Kumar")
print(teacher.find_previous_sibling("h2").text, "costs",
      teacher.find_next_sibling("span").text)            # Machine Learning costs Rs. 999

# 6. Header row -> column names, used to build dicts
headers = [th.text for th in soup.find("thead").find_all("th")]
first_row = soup.find("tbody").find("tr")
print(dict(zip(headers, [td.text for td in first_row.find_all("td")])))
# {'Name': 'Rajesh', 'Python': '88', 'ML': '79', 'Grade': 'A'}
