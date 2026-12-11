"""
Topic: Assignment vs Copy
-------------------------
A variable is a NAME (label) attached to an object in memory.

    a = [1, 2, 3]
    b = a          # NO copy: b is a second name for the SAME list

- id(x)    -> identity (memory address) of the object
- a is b   -> True if both names point to the same object
- a == b   -> True if the values are equal (may be different objects)

Mutable objects (list, dict, set, most custom objects) can change in place,
so a change through one name is visible through every other name.
Immutable objects (int, float, str, tuple, frozenset) can't change, so sharing them is safe.
"""

# 1. Assignment shares the object
a = [1, 2, 3]
b = a
print(a is b, id(a) == id(b))           # True True
b.append(4)
print(a)                                # [1, 2, 3, 4]   (a changed too!)

# 2. A real copy is a different object with equal values
c = a.copy()
print(c == a, c is a)                   # True False
c.append(5)
print(a, c)                             # [1, 2, 3, 4] [1, 2, 3, 4, 5]

# 3. Immutable objects: "changing" creates a NEW object
x = 10
y = x
y += 1                                  # y now points to a new int object
print(x, y)                             # 10 11

s1 = "ram"
s2 = s1
s2 += "esh"
print(s1, s2)                           # ram ramesh

# 4. Same rule for dicts
config = {"model": "claude-haiku-5-5", "temperature": 0.7}
settings = config                       # same dict
settings["temperature"] = 0.1
print(config["temperature"])            # 0.1   (config changed too)

# 5. Re-assigning a name vs changing the object
nums = [1, 2]
alias = nums
nums = [9, 9]                           # nums now points to a NEW list
print(alias)                            # [1, 2]   (alias still has the old list)

nums = [1, 2]
alias = nums
nums.append(3)                          # changes the SHARED list in place
print(alias)                            # [1, 2, 3]

# 6. Function arguments are also just names for the caller's objects
def add_item(items):
    items.append("new")                 # modifies the caller's list


cart = ["pen"]
add_item(cart)
print(cart)                             # ['pen', 'new']
