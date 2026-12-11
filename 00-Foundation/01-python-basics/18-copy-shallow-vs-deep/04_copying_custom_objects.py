"""
Topic: Copying Custom Objects
-----------------------------
copy.copy / copy.deepcopy work on your own classes too:
- copy.copy(obj)      -> new object, attributes point to the SAME values (shared lists!)
- copy.deepcopy(obj)  -> new object, attributes copied recursively

Customise the behaviour by defining:
- __copy__(self)            -> what copy.copy should return
- __deepcopy__(self, memo)  -> what copy.deepcopy should return (pass memo along)

For dataclasses, dataclasses.replace(obj, field=new) makes a shallow copy with changes.
"""

import copy
from dataclasses import dataclass, field, replace


# 1. Object with a list attribute: shallow copy shares the list
class Team:
    def __init__(self, name, members):
        self.name = name
        self.members = members


t1 = Team("AI", ["Rajesh", "Ram"])
t2 = copy.copy(t1)
t2.name = "ML"                          # rebinding an attribute: independent
t2.members.append("Suresh")             # changing the shared list: affects both
print(t1.name, t1.members)              # AI ['Rajesh', 'Ram', 'Suresh']

t3 = copy.deepcopy(t1)
t3.members.append("Yogesh")
print(t1.members)                       # ['Rajesh', 'Ram', 'Suresh']   (unchanged)
print(t3.members)                       # ['Rajesh', 'Ram', 'Suresh', 'Yogesh']


# 2. __copy__ and __deepcopy__: control how your object is copied
class Model:
    def __init__(self, name, weights, cache=None):
        self.name = name
        self.weights = weights          # big list: copy carefully
        self.cache = cache or {}        # should NOT be carried over to copies

    def __copy__(self):
        # shallow: share the weights, start with an empty cache
        return Model(self.name, self.weights)

    def __deepcopy__(self, memo):
        # deep: duplicate the weights, start with an empty cache
        return Model(copy.deepcopy(self.name, memo), copy.deepcopy(self.weights, memo))


m = Model("tiny-net", [0.1, 0.2, 0.3], cache={"x": 1})
m_shallow = copy.copy(m)
m_deep = copy.deepcopy(m)
print(m_shallow.weights is m.weights, m_shallow.cache)    # True {}
print(m_deep.weights is m.weights, m_deep.cache)          # False {}
m_deep.weights[0] = 9.9
print(m.weights)                        # [0.1, 0.2, 0.3]


# 3. Dataclasses: replace() makes a modified (shallow) copy
@dataclass
class Settings:
    model: str = "claude-haiku-5-5"
    temperature: float = 0.7
    stop: list[str] = field(default_factory=list)


base = Settings(stop=["END"])
precise = replace(base, temperature=0.0)
print(precise)                          # Settings(model='claude-haiku-5-5', temperature=0.0, stop=['END'])
print(base.temperature)                 # 0.7

# replace is SHALLOW: the stop list is shared
precise.stop.append("STOP")
print(base.stop)                        # ['END', 'STOP']

# Deep-copy first when the dataclass holds mutable fields you'll change
safe = replace(copy.deepcopy(base), temperature=0.2)
safe.stop.append("DONE")
print(base.stop, safe.stop)             # ['END', 'STOP'] ['END', 'STOP', 'DONE']
