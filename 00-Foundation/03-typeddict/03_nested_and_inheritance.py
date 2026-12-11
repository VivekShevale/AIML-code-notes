"""
Topic: Nested TypedDicts and Inheritance
----------------------------------------
- Nested: a value can itself be another TypedDict, or a list of them (just like nested JSON).
- Inheritance: class Child(Parent) gets all of Parent's keys and adds its own.
  (A TypedDict can only inherit from other TypedDicts, not from normal classes.)
- Typical use: give types to API responses and LLM chat messages that stay as dicts.
"""

from typing import Literal, NotRequired, TypedDict


# 1. Nested TypedDicts
class Address(TypedDict):
    city: str
    pincode: str


class Employee(TypedDict):
    name: str
    salary: int
    address: Address


e: Employee = {"name": "Suresh", "salary": 60000,
               "address": {"city": "Ahmedabad", "pincode": "380015"}}
print(e["address"]["city"])             # Ahmedabad


# 2. Inheritance: add keys to an existing shape
class Manager(Employee):
    team: list[str]


m: Manager = {"name": "Rajesh", "salary": 90000,
              "address": {"city": "Pune", "pincode": "411001"},
              "team": ["Ram", "Yogesh"]}
print(m["name"], m["team"])             # Rajesh ['Ram', 'Yogesh']
print(sorted(Manager.__required_keys__))   # ['address', 'name', 'salary', 'team']


# 3. Typing an API response
class Owner(TypedDict):
    login: str
    id: int


class Repo(TypedDict):
    name: str
    stars: int
    owner: Owner
    topics: list[str]


def parse_repo(raw: dict) -> Repo:
    """Convert a raw API dict into our typed shape (picks and renames fields)."""
    return {
        "name": raw["name"],
        "stars": raw["stargazers_count"],
        "owner": {"login": raw["owner"]["login"], "id": raw["owner"]["id"]},
        "topics": raw.get("topics", []),
    }


raw_json = {"name": "notes", "stargazers_count": 42, "owner": {"login": "ramesh", "id": 7}, "private": False}
repo = parse_repo(raw_json)
print(repo)
# {'name': 'notes', 'stars': 42, 'owner': {'login': 'ramesh', 'id': 7}, 'topics': []}


# 4. Typing LLM chat messages with Literal values
class ChatMessage(TypedDict):
    role: Literal["system", "user", "assistant"]    # only these 3 strings allowed
    content: str
    name: NotRequired[str]


class ChatRequest(TypedDict):
    model: str
    messages: list[ChatMessage]
    max_tokens: int


def build_request(question: str) -> ChatRequest:
    return {
        "model": "claude-sonnet-5-5",
        "max_tokens": 300,
        "messages": [
            {"role": "system", "content": "Answer briefly."},
            {"role": "user", "content": question},
        ],
    }


req = build_request("What is a TypedDict?")
print(len(req["messages"]), req["messages"][-1]["content"])   # 2 What is a TypedDict?
# {"role": "admin", ...}  -> editor error: "admin" is not one of the allowed literals


# 5. Walking nested data with type safety
def team_cities(managers: list[Manager]) -> dict[str, str]:
    return {mgr["name"]: mgr["address"]["city"] for mgr in managers}


print(team_cities([m]))                 # {'Rajesh': 'Pune'}
