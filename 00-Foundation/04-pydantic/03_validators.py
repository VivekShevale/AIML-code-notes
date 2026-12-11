"""
Topic: Validators and Computed Fields
-------------------------------------
When Field() rules aren't enough, write your own logic:

| Decorator                          | Runs on              | Use for                                  |
|------------------------------------|----------------------|------------------------------------------|
| @field_validator("x")              | one field            | clean / check a single value             |
| @field_validator("x", mode="before") | raw input, before type conversion | pre-process (e.g. split a string) |
| @model_validator(mode="after")     | whole model          | rules involving SEVERAL fields           |
| @computed_field + @property        | output only          | derived value included in model_dump()   |

Inside a validator: return the (possibly changed) value, or raise ValueError("message").
"""

from pydantic import BaseModel, ValidationError, computed_field, field_validator, model_validator


# 1. field_validator: clean and check one field
class SignUp(BaseModel):
    username: str
    email: str
    password: str
    confirm_password: str

    @field_validator("username")
    @classmethod
    def username_rules(cls, v: str) -> str:
        v = v.strip().lower()                   # cleaning: returned value is stored
        if not v.isalnum():
            raise ValueError("only letters and digits allowed")
        return v

    @field_validator("email")
    @classmethod
    def email_has_at(cls, v: str) -> str:
        if "@" not in v:
            raise ValueError("invalid email")
        return v.lower()

    @field_validator("password")
    @classmethod
    def strong_password(cls, v: str) -> str:
        if len(v) < 8 or v.isalpha():
            raise ValueError("min 8 chars and at least one non-letter")
        return v

    # 2. model_validator: compare fields with each other
    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("passwords do not match")
        return self


ok = SignUp(username="  Rajesh21 ", email="RAJESH@Mail.com", password="secret123", confirm_password="secret123")
print(ok.username, ok.email)        # rajesh21 rajesh@mail.com

try:
    SignUp(username="raj esh", email="no-at", password="short", confirm_password="x")
except ValidationError as e:
    for err in e.errors():
        print(" ", err["loc"], err["msg"])
#   ('username',) Value error, only letters and digits allowed
#   ('email',) Value error, invalid email
#   ('password',) Value error, min 8 chars and at least one non-letter
# (model_validator runs only after all fields are valid)

try:
    SignUp(username="ramesh", email="r@x.com", password="secret123", confirm_password="secret999")
except ValidationError as e:
    print(" ", e.errors()[0]["msg"])    #   Value error, passwords do not match


# 3. mode="before": transform raw input BEFORE type checking
class Article(BaseModel):
    title: str
    tags: list[str]

    @field_validator("tags", mode="before")
    @classmethod
    def split_tags(cls, v):
        if isinstance(v, str):                  # accept "ai, ml, python"
            return [t.strip() for t in v.split(",") if t.strip()]
        return v


print(Article(title="Intro", tags="ai, ml, python").tags)   # ['ai', 'ml', 'python']
print(Article(title="Intro", tags=["nlp"]).tags)            # ['nlp']


# 4. One validator for several fields
class Range(BaseModel):
    low: int
    high: int

    @field_validator("low", "high")
    @classmethod
    def non_negative(cls, v: int) -> int:
        if v < 0:
            raise ValueError("must be >= 0")
        return v

    @model_validator(mode="after")
    def check_order(self):
        if self.low > self.high:
            raise ValueError(f"low ({self.low}) must be <= high ({self.high})")
        return self


try:
    Range(low=10, high=5)
except ValidationError as e:
    print(e.errors()[0]["msg"])         # Value error, low (10) must be <= high (5)


# 5. computed_field: derived values that appear in output
class Rectangle(BaseModel):
    width: float
    height: float

    @computed_field
    @property
    def area(self) -> float:
        return self.width * self.height


r = Rectangle(width=3, height=4)
print(r.area)                           # 12.0
print(r.model_dump())                   # {'width': 3.0, 'height': 4.0, 'area': 12.0}
