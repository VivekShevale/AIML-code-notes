"""
Topic: List Methods
-------------------
append, extend, insert, remove, pop, clear, index, count, sort, reverse, copy

Most methods change the list IN PLACE and return None,
so never write  lst = lst.sort()  (lst becomes None).
"""

# 1. append(x): add ONE item at the end
fruits = ["apple", "banana"]
fruits.append("mango")
print(fruits)                   # ['apple', 'banana', 'mango']
fruits.append(["kiwi", "fig"])  # adds the whole list as ONE item
print(fruits)                   # ['apple', 'banana', 'mango', ['kiwi', 'fig']]

# 2. extend(iterable): add EACH item
fruits = ["apple", "banana"]
fruits.extend(["kiwi", "fig"])
print(fruits)                   # ['apple', 'banana', 'kiwi', 'fig']

# 3. insert(index, x): add at a position
fruits.insert(1, "cherry")
print(fruits)                   # ['apple', 'cherry', 'banana', 'kiwi', 'fig']

# 4. remove(x): delete the FIRST matching VALUE
fruits.remove("kiwi")
print(fruits)                   # ['apple', 'cherry', 'banana', 'fig']
# fruits.remove("grape")        # ValueError: list.remove(x): x not in list

# 5. pop(index): delete by INDEX and return it (default: last item)
last = fruits.pop()
print(last, fruits)             # fig ['apple', 'cherry', 'banana']
first = fruits.pop(0)
print(first, fruits)            # apple ['cherry', 'banana']

# 6. clear(): empty the list
temp = [1, 2, 3]
temp.clear()
print(temp)                     # []

# 7. index(x): position of the first match
nums = [5, 3, 8, 3, 1]
print(nums.index(3))            # 1
print(nums.index(3, 2))         # 3   (search from index 2)

# 8. count(x): how many times x appears
print(nums.count(3))            # 2

# 9. sort(): sort in place
nums.sort()
print(nums)                     # [1, 3, 3, 5, 8]
nums.sort(reverse=True)
print(nums)                     # [8, 5, 3, 3, 1]
words = ["banana", "Apple", "kiwi"]
words.sort()
print(words)                    # ['Apple', 'banana', 'kiwi']  (uppercase sorts first)
words.sort(key=len)             # sort by length
print(words)                    # ['kiwi', 'Apple', 'banana']
words.sort(key=str.lower)       # case-insensitive sort
print(words)                    # ['Apple', 'banana', 'kiwi']

# 10. reverse(): reverse the order in place (no sorting)
letters = ["a", "c", "b"]
letters.reverse()
print(letters)                  # ['b', 'c', 'a']

# 11. copy(): shallow copy (a new list)
original = [1, 2, 3]
duplicate = original.copy()
duplicate.append(4)
print(original, duplicate)      # [1, 2, 3] [1, 2, 3, 4]

# Shallow copy note: nested lists inside are still shared
nested = [[1, 2], [3, 4]]
shallow = nested.copy()
shallow[0].append(99)
print(nested)                   # [[1, 2, 99], [3, 4]]  (inner list shared)
import copy
deep = copy.deepcopy(nested)    # fully independent copy
deep[0].append(100)
print(nested, deep)             # [[1, 2, 99], [3, 4]] [[1, 2, 99, 100], [3, 4]]
