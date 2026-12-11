"""
Topic: Field Constraints with Field()
-------------------------------------
Field() adds validation rules and metadata to a field:

    age: int = Field(ge=0, le=120)

| Argument                    | Applies to      | Rule                               |
|-----------------------------|-----------------|------------------------------------|
| gt, ge, lt, le              | numbers         | >, >=, <, <=                       |
| multiple_of                 | numbers         | value % n == 0                     |
| min_length, max_length      | str, list       | length limits                      |
| pattern                     | str             | must match a regex                 |
| default / default_factory   | any             | static default / function default  |
| description, examples       | any             | docs (appear in JSON Schema)       |
| alias                       | any             | different name in input data       |

Annotated[...] lets you reuse a constrained type in many models.
"""

from typing import Annotated
from uuid import uuid4

from pydantic import BaseModel, Field, ValidationError


class Student(BaseModel):
    name: str = Field(min_length=2, max_length=30)
    age: int = Field(ge=16, le=60)
    cgpa: float = Field(ge=0, le=10)
    roll_no: str = Field(pattern=r"^\d{2}[A-Z]{2}\d{3}$", description="e.g. 23AI042")
    skills: list[str] = Field(default_factory=list, max_length=5)


# 1. Valid data
s = Student(name="Rajesh", age=21, cgpa=8.7, roll_no="23AI042")
print(s)    # name='Rajesh' age=21 cgpa=8.7 roll_no='23AI042' skills=[]

# 2. Every rule is checked
try:
    Student(name="R", age=12, cgpa=11, roll_no="ai42", skills=["a"] * 6)
except ValidationError as e:
    for err in e.errors():
        print(f"  {err['loc'][0]:8} {err['msg']}")
#   name     String should have at least 2 characters
#   age      Input should be greater than or equal to 16
#   cgpa     Input should be less than or equal to 10
#   roll_no  String should match pattern '^\d{2}[A-Z]{2}\d{3}$'
#   skills   List should have at most 5 items after validation, not 6

# 3. default_factory: a NEW default for each instance (never use a mutable default like [])
a = Student(name="Ram", age=20, cgpa=7, roll_no="23AI001")
b = Student(name="Yogesh", age=20, cgpa=7, roll_no="23AI002")
a.skills.append("python")
print(a.skills, b.skills)           # ['python'] []


# 4. Function defaults: unique id per object
class Order(BaseModel):
    order_id: str = Field(default_factory=lambda: uuid4().hex[:8])
    amount: float = Field(gt=0, multiple_of=0.5)


print(len(Order(amount=10.5).order_id))     # 8
try:
    Order(amount=10.3)
except ValidationError as e:
    print(e.errors()[0]["msg"])     # Input should be a multiple of 0.5

# 5. Reusable constrained types with Annotated
Percentage = Annotated[float, Field(ge=0, le=100)]
NonEmptyStr = Annotated[str, Field(min_length=1)]


class ExamResult(BaseModel):
    subject: NonEmptyStr
    score: Percentage
    attendance: Percentage


print(ExamResult(subject="ML", score=91.5, attendance=88))
# subject='ML' score=91.5 attendance=88.0

# 6. description and examples show up in the JSON Schema (used by FastAPI docs and LLM tools)
print(Student.model_json_schema()["properties"]["roll_no"])
# {'description': 'e.g. 23AI042', 'pattern': '^\\d{2}[A-Z]{2}\\d{3}$', 'title': 'Roll No', 'type': 'string'}
