# 09. Object-Oriented Programming (OOP)

## 📌 Topics Covered
- Classes, objects, `__init__`, instance vs class attributes, methods, `self`
- `@staticmethod`, `@classmethod`, `@property` (getter/setter)
- Encapsulation: public / `_protected` / `__private`, name mangling, getters/setters
- Abstraction: `abc.ABC`, `@abstractmethod`
- Inheritance: single, multilevel, multiple, `super()`, MRO
- Polymorphism, operator overloading, dunder methods
- Dataclasses
- `__slots__`: fixed attributes, less memory

## Files
| File | Covers |
|---|---|
| [01_classes_objects.py](01_classes_objects.py) | Class, object, `__init__`, `self`, instance/class attributes, methods |
| [02_static_class_property.py](02_static_class_property.py) | Instance vs class vs static methods, `@property` + setter |
| [03_encapsulation.py](03_encapsulation.py) | Access conventions, name mangling, getters/setters, private methods |
| [04_abstraction.py](04_abstraction.py) | `ABC`, `@abstractmethod`, instantiation errors, swapping implementations |
| [05_inheritance.py](05_inheritance.py) | Single, multilevel, multiple inheritance, `super()`, MRO |
| [06_polymorphism_dunder.py](06_polymorphism_dunder.py) | Overriding, duck typing, operator overloading, dunder methods |
| [07_dataclasses.py](07_dataclasses.py) | `@dataclass`, `field`, `default_factory`, `frozen`, `order` |
| [08_slots.py](08_slots.py) | `__slots__`, no `__dict__`, memory savings, inheritance caveat, `dataclass(slots=True)` |

## Encapsulation vs Abstraction
| | Encapsulation | Abstraction |
|---|---|---|
| Goal | Hide **data**, control access | Hide **implementation**, show only the interface |
| Question answered | "Who can touch this data?" | "What can this object do?" |
| Python tool | `_x`, `__x`, getters/setters, `@property` | `abc.ABC`, `@abstractmethod` |
| Example | `__balance` changed only via `deposit()` | `Shape.area()` declared, each child implements it |

## Quick Reference: 4 Pillars of OOP
| Pillar | Meaning | Python tool |
|---|---|---|
| Encapsulation | Bundle data + methods, hide internals | `_x`, `__x`, `@property` |
| Abstraction | Show *what*, hide *how* | `abc.ABC`, `@abstractmethod` |
| Inheritance | Child reuses parent's code | `class Child(Parent)`, `super()` |
| Polymorphism | Same call, different behaviour | Method overriding, duck typing, dunders |

## Quick Reference: Method Types
| Type | Decorator | First arg | Access |
|---|---|---|---|
| Instance method | none | `self` | Object + class data |
| Class method | `@classmethod` | `cls` | Class data only |
| Static method | `@staticmethod` | none | Neither (utility function) |

## Quick Reference: Common Dunder Methods
| Method | Triggered by |
|---|---|
| `__init__` | `Obj()` |
| `__str__` / `__repr__` | `print(obj)` / `repr(obj)`, shell |
| `__add__`, `__sub__`, `__mul__` | `+`, `-`, `*` |
| `__eq__`, `__lt__`, `__gt__` | `==`, `<`, `>` |
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[i]`, `for x in obj` |
| `__contains__` | `x in obj` |
| `__call__` | `obj()` |
