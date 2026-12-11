"""
Topic: Pydantic BaseModel Basics
--------------------------------
Inherit from BaseModel and declare fields with type hints:

    class User(BaseModel):
        name: str              # required
        age: int = 18          # default -> optional
        email: str | None = None

On creation Pydantic:
1. checks every field is present (unless it has a default)
2. CONVERTS compatible values ("21" -> 21, "true" -> True)   ("lax" mode, the default)
3. raises ValidationError listing ALL problems if anything is invalid
"""

from datetime import date

from pydantic import BaseModel, ConfigDict, ValidationError


class User(BaseModel):
    name: str
    age: int
    is_active: bool = True              # default value
    email: str | None = None            # optional, may be None
    joined: date | None = None


# 1. Create a model (keyword arguments)
u = User(name="Rajesh", age=21)
print(u)                    # name='Rajesh' age=21 is_active=True email=None joined=None
print(u.name, u.age)        # Rajesh 21

# 2. Type coercion: compatible values are converted
u2 = User(name="Ramesh", age="22", is_active="yes", joined="2026-12-04")
print(u2.age, type(u2.age))         # 22 <class 'int'>
print(u2.is_active, u2.joined)      # True 2026-12-04
print(type(u2.joined))              # <class 'datetime.date'>

# 3. Create from a dict
data = {"name": "Suresh", "age": 30, "email": "suresh@example.com"}
u3 = User(**data)                   # unpack
u4 = User.model_validate(data)      # recommended way
print(u3 == u4)                     # True

# 4. ValidationError: shows every problem at once
try:
    User(name=123, age="abc")
except ValidationError as e:
    print(e.error_count(), "errors")    # 2 errors
    for err in e.errors():
        print(" ", err["loc"], "->", err["msg"])
#   ('name',) -> Input should be a valid string
#   ('age',) -> Input should be a valid integer, unable to parse string as an integer

# 5. Missing required field
try:
    User(name="Ram")
except ValidationError as e:
    print(e.errors()[0]["type"], e.errors()[0]["loc"])   # missing ('age',)

# 6. Validation also happens... only at creation (by default), not on assignment
u.age = "not a number"              # allowed! (see validate_assignment below)
print(u.age)                        # not a number


class SafeUser(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    name: str
    age: int


su = SafeUser(name="Yogesh", age=25)
try:
    su.age = "abc"
except ValidationError as e:
    print("Assignment blocked:", e.errors()[0]["msg"])
# Assignment blocked: Input should be a valid integer, unable to parse string as an integer

# 7. Strict mode: no conversion at all
class StrictUser(BaseModel):
    model_config = ConfigDict(strict=True)
    age: int


try:
    StrictUser(age="21")
except ValidationError as e:
    print("Strict:", e.errors()[0]["msg"])      # Strict: Input should be a valid integer

# 8. Models are regular classes: methods work as usual
class Product(BaseModel):
    name: str
    price: float
    qty: int = 1

    def total(self) -> float:
        return self.price * self.qty


print(Product(name="Pen", price="10.5", qty=3).total())   # 31.5
