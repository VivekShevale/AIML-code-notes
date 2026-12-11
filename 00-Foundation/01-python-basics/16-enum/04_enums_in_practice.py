"""
Topic: Enums in Practice
------------------------
Enums are normal classes, so they can have methods and properties.
Common real uses:
- match-case on enum members (clear, exhaustive branching)
- JSON: enums are not JSON-serializable by default -> use StrEnum or .value
- Config for an LLM app: allowed models and message roles as enums
"""

import json
from enum import Enum, StrEnum, auto


# 1. Methods and properties on an enum
class Planet(Enum):
    MERCURY = (3.303e23, 2.4397e6)
    EARTH = (5.976e24, 6.37814e6)

    def __init__(self, mass, radius):   # tuple value is unpacked into these
        self.mass = mass
        self.radius = radius

    @property
    def surface_gravity(self) -> float:
        G = 6.673e-11
        return G * self.mass / (self.radius ** 2)


print(round(Planet.EARTH.surface_gravity, 2))   # 9.8


class OrderStatus(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

    @property
    def is_final(self) -> bool:
        return self in (OrderStatus.DELIVERED, OrderStatus.CANCELLED)

    @classmethod
    def active(cls) -> list["OrderStatus"]:
        return [s for s in cls if not s.is_final]


print(OrderStatus.SHIPPED.is_final)             # False
print([s.value for s in OrderStatus.active()])  # ['pending', 'shipped']


# 2. match-case on enum members
def next_step(status: OrderStatus) -> str:
    match status:
        case OrderStatus.PENDING:
            return "Pack the order"
        case OrderStatus.SHIPPED:
            return "Track delivery"
        case OrderStatus.DELIVERED | OrderStatus.CANCELLED:
            return "Nothing to do"


for s in OrderStatus:
    print(f"{s.value:10} -> {next_step(s)}")
# pending    -> Pack the order
# shipped    -> Track delivery
# delivered  -> Nothing to do
# cancelled  -> Nothing to do

# 3. JSON serialization
try:
    json.dumps({"status": OrderStatus.SHIPPED})
except TypeError as e:
    print("Error:", e)          # Error: Object of type OrderStatus is not JSON serializable

print(json.dumps({"status": OrderStatus.SHIPPED.value}))    # {"status": "shipped"}


class Level(StrEnum):
    DEBUG = auto()
    INFO = auto()


print(json.dumps({"level": Level.INFO}))        # {"level": "info"}   (StrEnum just works)

# And back: JSON string -> enum member
data = json.loads('{"status": "delivered"}')
print(OrderStatus(data["status"]))              # OrderStatus.DELIVERED


# 4. LLM app config: allowed models and roles
class Model(StrEnum):
    HAIKU = "claude-haiku-5-5"
    SONNET = "claude-sonnet-5-5"
    OPUS = "claude-opus-5-5"

    @property
    def max_tokens(self) -> int:
        return {Model.HAIKU: 1024, Model.SONNET: 4096, Model.OPUS: 8192}[self]


class Role(StrEnum):
    SYSTEM = auto()
    USER = auto()
    ASSISTANT = auto()


def build_request(model: Model, question: str) -> dict:
    return {
        "model": model,                         # StrEnum -> plain string in JSON
        "max_tokens": model.max_tokens,
        "messages": [{"role": Role.USER, "content": question}],
    }


req = build_request(Model.SONNET, "Explain enums")
print(json.dumps(req))
# {"model": "claude-sonnet-5-5", "max_tokens": 4096, "messages": [{"role": "user", "content": "Explain enums"}]}

# Validating a model name that came from a config file or user input
for name in ["claude-opus-5-5", "gpt-x"]:
    try:
        print("OK:", Model(name).name)
    except ValueError:
        print("Unknown model:", name, "| allowed:", [m.value for m in Model])
# OK: OPUS
# Unknown model: gpt-x | allowed: ['claude-haiku-5-5', 'claude-sonnet-5-5', 'claude-opus-5-5']
