"""
Topic: Scope (Local, Global, Nonlocal)
--------------------------------------
Scope = the region of code where a variable is visible.

LEGB rule (lookup order):
  L - Local      : inside the current function
  E - Enclosing  : inside an outer function (for nested functions)
  G - Global     : at the top level of the file
  B - Built-in   : Python's names like print, len

- Reading a global inside a function works.
- ASSIGNING to it creates a new local, unless you declare it 'global'.
- 'nonlocal' lets a nested function change a variable of the enclosing function.
"""

# 1. Local variable: exists only inside the function
def func():
    message = "I am local"
    print(message)


func()                                  # I am local
# print(message)                        # NameError: name 'message' is not defined

# 2. Global variable: readable everywhere
company = "OpenLab"


def show():
    print("Company:", company)          # reads the global


show()                                  # Company: OpenLab

# 3. Same name: the local shadows the global
x = 10


def shadow():
    x = 99                              # new LOCAL x, the global is untouched
    print("Inside:", x)


shadow()                                # Inside: 99
print("Outside:", x)                    # Outside: 10

# 4. global keyword: modify the global variable
counter = 0


def increment():
    global counter
    counter += 1


increment()
increment()
print("Counter:", counter)              # Counter: 2

# Without 'global', counter += 1 raises UnboundLocalError


# 5. nonlocal keyword: modify the enclosing function's variable
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    inner()
    inner()
    print("Count in outer:", count)     # Count in outer: 2


outer()


# 6. LEGB in action
name = "global"


def level1():
    name = "enclosing"

    def level2():
        name = "local"
        print(name)                     # local
    level2()
    print(name)                         # enclosing


level1()
print(name)                             # global
print(len("abc"))                       # 3  (len found in Built-in scope)

# Best practice: avoid 'global'; pass values in as arguments and return results.
