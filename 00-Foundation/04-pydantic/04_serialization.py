"""
Topic: Serialization (Model <-> dict / JSON / JSON Schema)
----------------------------------------------------------
| Direction            | Method                              |
|----------------------|-------------------------------------|
| dict  -> model       | Model.model_validate(dict)          |
| JSON  -> model       | Model.model_validate_json(str)      |
| model -> dict        | obj.model_dump(...)                 |
| model -> JSON        | obj.model_dump_json(...)            |
| model -> new model   | obj.model_copy(update={...})        |
| class -> JSON Schema | Model.model_json_schema()           |

model_dump options: include, exclude, exclude_none, exclude_defaults, by_alias, mode="json"
Aliases: accept/produce a different key name (e.g. camelCase JSON <-> snake_case Python).
"""

import json
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class User(BaseModel):
    id: int
    name: str
    email: str | None = None
    role: str = "user"
    created_at: datetime


u = User(id=1, name="Rajesh", created_at="2026-12-04T10:30:00")

# 1. model_dump: to a Python dict
print(u.model_dump())
# {'id': 1, 'name': 'Rajesh', 'email': None, 'role': 'user', 'created_at': datetime.datetime(2026, 12, 4, 10, 30)}

# mode="json" makes every value JSON-friendly (datetime -> str)
print(u.model_dump(mode="json")["created_at"])          # 2026-12-04T10:30:00

# 2. Choosing fields
print(u.model_dump(include={"id", "name"}))             # {'id': 1, 'name': 'Rajesh'}
print(u.model_dump(exclude={"created_at"}))             # {'id': 1, 'name': 'Rajesh', 'email': None, 'role': 'user'}
print(u.model_dump(exclude_none=True, exclude_defaults=True, exclude={"created_at"}))
# {'id': 1, 'name': 'Rajesh'}

# 3. model_dump_json: straight to a JSON string
print(u.model_dump_json())
# {"id":1,"name":"Rajesh","email":null,"role":"user","created_at":"2026-12-04T10:30:00"}
print(u.model_dump_json(indent=2, exclude={"email", "role"}))
# {
#   "id": 1,
#   "name": "Rajesh",
#   "created_at": "2026-12-04T10:30:00"
# }

# 4. model_validate_json: parse + validate JSON text in one step
raw = '{"id": "2", "name": "Ramesh", "created_at": "2026-01-15T08:00:00"}'
u2 = User.model_validate_json(raw)
print(u2.id, u2.created_at.year)                        # 2 2026

# Round trip: model -> JSON -> model gives an equal model
print(User.model_validate_json(u.model_dump_json()) == u)   # True

# 5. model_copy: a changed copy (original untouched)
admin = u.model_copy(update={"role": "admin"})
print(u.role, admin.role)                               # user admin


# 6. Aliases: input data uses different key names
class Repo(BaseModel):
    name: str
    stars: int = Field(alias="stargazers_count")
    full_name: str = Field(alias="fullName")


api_data = {"name": "notes", "stargazers_count": 42, "fullName": "ramesh/notes"}
repo = Repo.model_validate(api_data)
print(repo.stars, repo.full_name)                       # 42 ramesh/notes
print(repo.model_dump())                                # {'name': 'notes', 'stars': 42, 'full_name': 'ramesh/notes'}
print(repo.model_dump(by_alias=True))                   # {'name': 'notes', 'stargazers_count': 42, 'fullName': 'ramesh/notes'}


# 7. alias_generator: camelCase JSON for every field automatically
class ApiResponse(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)
    user_id: int
    first_name: str
    is_verified: bool


resp = ApiResponse.model_validate({"userId": 7, "firstName": "Suresh", "isVerified": True})
print(resp.first_name)                                  # Suresh
print(resp.model_dump_json(by_alias=True))              # {"userId":7,"firstName":"Suresh","isVerified":true}
print(ApiResponse(user_id=8, first_name="Ram", is_verified=False).user_id)   # 8 (populate_by_name)


# 8. JSON Schema: a machine-readable description of the model
class Product(BaseModel):
    """A product in the store."""
    name: str = Field(description="Product name")
    price: float = Field(gt=0, description="Price in INR")
    tags: list[str] = []


print(json.dumps(Product.model_json_schema(), indent=2))
# {
#   "description": "A product in the store.",
#   "properties": {
#     "name": {"description": "Product name", "title": "Name", "type": "string"},
#     "price": {"description": "Price in INR", "exclusiveMinimum": 0, "title": "Price", "type": "number"},
#     "tags": {"default": [], "items": {"type": "string"}, "title": "Tags", "type": "array"}
#   },
#   "required": ["name", "price"],
#   "title": "Product",
#   "type": "object"
# }
