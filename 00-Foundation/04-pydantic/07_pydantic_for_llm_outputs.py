"""
Topic: Pydantic for LLM Outputs and Tool Schemas
------------------------------------------------
LLMs return TEXT. When you ask for JSON, the reply can be wrong: missing fields, wrong types,
extra text around the JSON. Pydantic turns that text into a trusted Python object, or tells
you exactly what's wrong so you can retry.

Typical flow:
    1. Define the output shape as a BaseModel.
    2. Put Model.model_json_schema() in the prompt or as a tool's input_schema.
    3. Parse the reply with Model.model_validate_json(text).
    4. On ValidationError: send the errors back to the LLM and ask again (retry).

The LLM is FAKED below (fake_llm) so this file runs offline without an API key.
SDKs like anthropic/openai, and libraries like instructor, use this exact pattern.
"""

import json
import re
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


# 1. The structure we want back
class Sentiment(BaseModel):
    label: Literal["positive", "negative", "neutral"]
    confidence: float = Field(ge=0, le=1)
    keywords: list[str] = Field(max_length=5, description="Most important words")


# 2. A schema the LLM can follow (goes in the prompt or a tool definition)
schema = Sentiment.model_json_schema()
print(json.dumps(schema["properties"]["label"]))
# {"enum": ["positive", "negative", "neutral"], "title": "Label", "type": "string"}


# 3. Fake LLM replies: first a bad one, then a corrected one
REPLIES = iter([
    'Sure! Here is the result: {"label": "very positive", "confidence": 1.4, "keywords": ["fast"]}',
    '```json\n{"label": "positive", "confidence": 0.93, "keywords": ["fast", "battery"]}\n```',
])


def fake_llm(prompt: str) -> str:
    return next(REPLIES)


def extract_json(text: str) -> str:
    """LLMs often wrap JSON in prose or ```json fences: grab the {...} part."""
    match = re.search(r"\{.*\}", text, re.DOTALL)
    return match.group() if match else text


# 4. Parse with retries, feeding validation errors back to the model
def get_structured(review: str, max_retries: int = 2) -> Sentiment:
    prompt = f"Classify this review. Reply with JSON matching this schema:\n{json.dumps(schema)}\n\nReview: {review}"
    for attempt in range(1, max_retries + 1):
        reply = fake_llm(prompt)
        try:
            result = Sentiment.model_validate_json(extract_json(reply))
            print(f"Attempt {attempt}: valid")
            return result
        except ValidationError as e:
            problems = "; ".join(f"{err['loc'][0]}: {err['msg']}" for err in e.errors())
            print(f"Attempt {attempt}: invalid -> {problems}")
            prompt += f"\n\nYour last answer was invalid ({problems}). Return corrected JSON only."
    raise RuntimeError("LLM did not return valid JSON")


result = get_structured("The laptop is fast and the battery lasts all day!")
# Attempt 1: invalid -> label: Input should be 'positive', 'negative' or 'neutral'; confidence: Input should be less than or equal to 1
# Attempt 2: valid
print(result)                       # label='positive' confidence=0.93 keywords=['fast', 'battery']
print(result.label, result.keywords[0])     # positive fast   (typed attributes, safe to use)


# 5. Tool / function-calling schema from a model
class GetWeather(BaseModel):
    """Get the current weather for a city."""
    city: str = Field(description="City name, e.g. Ahmedabad")
    unit: Literal["celsius", "fahrenheit"] = "celsius"


tool = {
    "name": "get_weather",
    "description": GetWeather.__doc__,
    "input_schema": GetWeather.model_json_schema(),     # format used by the Claude API
}
print(json.dumps(tool["input_schema"]["required"]))     # ["city"]

# When the model calls the tool, validate its arguments before running your function
tool_call_args = {"city": "Pune", "unit": "celsius"}
args = GetWeather.model_validate(tool_call_args)
print(f"Calling weather API for {args.city} in {args.unit}")   # Calling weather API for Pune in celsius


# 6. Extracting a list of records from unstructured text
class Person(BaseModel):
    name: str
    age: int
    city: str


class People(BaseModel):
    people: list[Person]


llm_reply = '{"people": [{"name": "Ram", "age": "25", "city": "Surat"}, {"name": "Yogesh", "age": 31, "city": "Pune"}]}'
people = People.model_validate_json(llm_reply).people
print([(p.name, p.age) for p in people])    # [('Ram', 25), ('Yogesh', 31)]
