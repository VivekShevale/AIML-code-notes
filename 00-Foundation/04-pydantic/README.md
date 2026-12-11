# Pydantic

**Pydantic** validates and converts data at runtime using type hints. You define a class;
Pydantic checks every input against it and raises a clear `ValidationError` when data is wrong.

Used everywhere in AI engineering: **FastAPI** request/response bodies, **LLM structured outputs**,
**tool/function-calling schemas**, and **app configuration**.

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

User(name="Rajesh", age="21")   # age converted to 21
User(name="Rajesh", age="abc")  # ValidationError
```

```sh
pip install -r requirements.txt     # pydantic v2, pydantic-settings
```

## 📌 Topics Covered
- `BaseModel`: fields, defaults, `Optional`, type coercion, `ValidationError`, strict mode
- `Field(...)`: `gt`/`ge`/`lt`/`le`, `min_length`/`max_length`, `pattern`, `default_factory`, `description`
- Validators: `@field_validator`, `@model_validator`, `@computed_field`
- Serialization: `model_dump`, `model_dump_json`, `model_validate`, `model_validate_json`, `model_copy`, `model_json_schema`, aliases
- Nested models, `list[Model]`, `Literal`, `Enum`, `ConfigDict` (`extra`, `frozen`, `str_strip_whitespace`)
- `TypeAdapter`: validate non-model types (lists, TypedDicts from [03-typeddict](../03-typeddict/))
- Pydantic for LLMs: validate model JSON output, generate tool schemas, retry on error
- `pydantic-settings`: typed config from `.env` / environment variables

## Files
| File | Covers |
|---|---|
| [01_basemodel_basics.py](01_basemodel_basics.py) | Define a model, coercion, errors, strict mode |
| [02_field_constraints.py](02_field_constraints.py) | `Field()` rules and metadata |
| [03_validators.py](03_validators.py) | Custom validation logic, computed fields |
| [04_serialization.py](04_serialization.py) | Model ↔ dict / JSON / JSON Schema, aliases |
| [05_nested_models_and_config.py](05_nested_models_and_config.py) | Nested models, `Literal`, `Enum`, `ConfigDict` |
| [06_typeadapter.py](06_typeadapter.py) | Validate lists, dicts and TypedDicts without a model |
| [07_pydantic_for_llm_outputs.py](07_pydantic_for_llm_outputs.py) | Parse LLM JSON, tool schemas, retry loop |
| [08_pydantic_settings.py](08_pydantic_settings.py) | Config from environment variables |

## Most-used API (Pydantic v2)
| Task | Code |
|---|---|
| Validate a dict | `User.model_validate(data)` or `User(**data)` |
| Validate a JSON string | `User.model_validate_json(text)` |
| Model → dict | `user.model_dump()` |
| Model → JSON string | `user.model_dump_json()` |
| Copy with changes | `user.model_copy(update={"age": 22})` |
| JSON Schema (for LLM tools, OpenAPI) | `User.model_json_schema()` |
| Catch errors | `except ValidationError as e: e.errors()` |

> Pydantic v1 names (`.dict()`, `.json()`, `parse_obj`, `@validator`) are deprecated. Use the v2 names above.

## dict vs TypedDict vs dataclass vs Pydantic
| | `dict` | `TypedDict` | `@dataclass` | Pydantic |
|---|---|---|---|---|
| Runtime validation | ❌ | ❌ | ❌ | ✅ |
| Converts `"21"` → `21` | ❌ | ❌ | ❌ | ✅ |
| JSON in/out built in | ❌ | ❌ | ❌ | ✅ |
| JSON Schema | ❌ | ❌ | ❌ | ✅ |
| Overhead | none | none | low | higher (validates) |
| Best for | quick data | typing existing dicts | internal objects | **untrusted input**: APIs, files, LLMs, config |
