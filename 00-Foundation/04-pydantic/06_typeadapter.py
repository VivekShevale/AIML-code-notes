"""
Topic: TypeAdapter
------------------
BaseModel validates objects. TypeAdapter validates ANY type without writing a model:
list[int], dict[str, float], a TypedDict, a dataclass, a union...

    adapter = TypeAdapter(list[int])
    adapter.validate_python(["1", 2])      # [1, 2]
    adapter.validate_json('[1, 2]')        # parse + validate JSON
    adapter.dump_json(value)               # to JSON bytes
    adapter.json_schema()                  # JSON Schema

Handy to add runtime validation to TypedDicts (see 03-typeddict) and plain containers.

Note: on Python < 3.12 Pydantic needs TypedDict from typing_extensions (installed with pydantic),
not from typing; otherwise it raises PydanticUserError.
"""

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel, TypeAdapter, ValidationError
from typing_extensions import TypedDict      # works on every Python version

# 1. Simple containers
ints = TypeAdapter(list[int])
print(ints.validate_python(["1", 2, 3.0]))          # [1, 2, 3]
try:
    ints.validate_python([1, "x"])
except ValidationError as e:
    print(e.errors()[0]["loc"], e.errors()[0]["msg"])
# (1,) Input should be a valid integer, unable to parse string as an integer

scores = TypeAdapter(dict[str, float])
print(scores.validate_json('{"rajesh": "8.5", "ram": 9}'))   # {'rajesh': 8.5, 'ram': 9.0}


# 2. Runtime validation for a TypedDict
class Student(TypedDict):
    name: str
    roll: int
    marks: list[int]


student_adapter = TypeAdapter(Student)
s = student_adapter.validate_python({"name": "Ramesh", "roll": "2", "marks": ["70", 80]})
print(s, type(s))       # {'name': 'Ramesh', 'roll': 2, 'marks': [70, 80]} <class 'dict'>  (still a dict)
try:
    student_adapter.validate_python({"name": "Ramesh"})
except ValidationError as e:
    print(e.error_count(), "errors:", [err["loc"][0] for err in e.errors()])
# 2 errors: ['roll', 'marks']


# 3. A list of models from a JSON API response
class Item(BaseModel):
    id: int
    title: str


items = TypeAdapter(list[Item]).validate_json('[{"id": 1, "title": "Pen"}, {"id": "2", "title": "Book"}]')
print(items)            # [Item(id=1, title='Pen'), Item(id=2, title='Book')]


# 4. Dataclasses get validation too
@dataclass
class Point:
    x: float
    y: float


print(TypeAdapter(Point).validate_python({"x": "1.5", "y": 2}))   # Point(x=1.5, y=2.0)

# 5. Unions and Literal
Status = TypeAdapter(Literal["ok", "error"] | int)
print(Status.validate_python("ok"), Status.validate_python("404"))   # ok 404

# 6. Dump and schema
print(ints.dump_json([1, 2, 3]))                    # b'[1,2,3]'
print(student_adapter.json_schema()["required"])    # ['name', 'roll', 'marks']
