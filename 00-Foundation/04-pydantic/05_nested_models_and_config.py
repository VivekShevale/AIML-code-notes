"""
Topic: Nested Models, Literal, Enum and ConfigDict
--------------------------------------------------
- A field's type can be another BaseModel, a list of models, or a dict of models.
  Nested dicts in the input are validated and converted into model objects automatically.
- Literal["a", "b"]: only these exact values are allowed.
- Enum: a named set of allowed values.
- model_config = ConfigDict(...) controls model behaviour:

| Option                      | Effect                                          |
|-----------------------------|-------------------------------------------------|
| extra="ignore" (default)    | unknown keys are silently dropped               |
| extra="forbid"              | unknown keys raise an error                     |
| extra="allow"               | unknown keys are kept                           |
| frozen=True                 | immutable (and hashable) model                  |
| str_strip_whitespace=True   | trims spaces from all strings                   |
| str_to_lower=True           | lowercases all strings                          |
| validate_assignment=True    | re-validate when a field is assigned            |
| use_enum_values=True        | store enum .value instead of the Enum member    |
"""

from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError


# 1. Nested models
class Address(BaseModel):
    city: str
    pincode: str


class Course(BaseModel):
    code: str
    credits: int


class Student(BaseModel):
    name: str
    address: Address                    # one nested model
    courses: list[Course] = []          # list of models
    grades: dict[str, float] = {}       # dict of simple values


data = {
    "name": "Rajesh",
    "address": {"city": "Pune", "pincode": "411001"},
    "courses": [{"code": "ML101", "credits": "4"}, {"code": "DL201", "credits": 3}],
    "grades": {"ML101": "8.5"},
}
s = Student.model_validate(data)
print(s.address.city)                   # Pune
print(type(s.address).__name__)         # Address
print(sum(c.credits for c in s.courses))    # 7
print(s.grades)                         # {'ML101': 8.5}

# Errors show the full path to the bad value
try:
    Student.model_validate({"name": "Ram", "address": {"city": "Surat"},
                            "courses": [{"code": "X", "credits": "four"}]})
except ValidationError as e:
    for err in e.errors():
        print(" ", err["loc"], err["msg"])
#   ('address', 'pincode') Field required
#   ('courses', 0, 'credits') Input should be a valid integer, unable to parse string as an integer


# 2. Literal and Enum
class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Ticket(BaseModel):
    title: str
    status: Literal["open", "in_progress", "closed"] = "open"
    priority: Priority = Priority.MEDIUM


t = Ticket(title="Login bug", priority="high")
print(t.status, t.priority, t.priority.value)   # open Priority.HIGH high
try:
    Ticket(title="x", status="done")
except ValidationError as e:
    print(e.errors()[0]["msg"])
# Input should be 'open', 'in_progress' or 'closed'


# 3. extra: what to do with unknown keys
class Default(BaseModel):
    name: str


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str


print(Default(name="Suresh", age=30))       # name='Suresh'   (age dropped)
try:
    Strict(name="Suresh", age=30)
except ValidationError as e:
    print(e.errors()[0]["loc"], e.errors()[0]["msg"])   # ('age',) Extra inputs are not permitted


# 4. frozen: immutable, hashable models
class Point(BaseModel):
    model_config = ConfigDict(frozen=True)
    x: int
    y: int


p = Point(x=1, y=2)
try:
    p.x = 10
except ValidationError as e:
    print(e.errors()[0]["msg"])             # Instance is frozen
print({p, Point(x=1, y=2)})                 # {Point(x=1, y=2)}   (hashable -> usable in sets)


# 5. String cleaning options
class Contact(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, str_to_lower=True)
    email: str
    city: str


print(Contact(email="  YOGESH@Mail.COM ", city=" Ahmedabad"))
# email='yogesh@mail.com' city='ahmedabad'


# 6. Self-referencing (recursive) model: a comment thread
class Comment(BaseModel):
    author: str
    text: str
    replies: list["Comment"] = []


thread = Comment.model_validate({
    "author": "Ram", "text": "Nice notes!",
    "replies": [{"author": "Ramesh", "text": "Thanks", "replies": [{"author": "Ram", "text": ":)"}]}],
})
print(thread.replies[0].replies[0].text)    # :)
