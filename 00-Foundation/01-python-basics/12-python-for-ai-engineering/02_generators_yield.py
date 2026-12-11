"""
Topic: Generators and yield
---------------------------
A generator function uses `yield` instead of `return`. Calling it returns a
generator object that produces values ONE AT A TIME, pausing after each yield
and resuming from that point on the next request.

- Lazy: values are computed only when asked (next(), for loop)
- Memory-efficient: never stores the whole sequence
- Single-use: once exhausted, it's empty

Generator expression: like a list comprehension but with ( ) -> (x*x for x in data)
yield from iterable : yields every item from another iterable/generator
"""

import sys
import time


# 1. A simple generator
def count_up(n):
    print("Starting")
    for i in range(1, n + 1):
        yield i                         # pause here, hand back i
    print("Finished")


gen = count_up(3)
print(gen)                              # <generator object count_up at 0x...>
print(next(gen))                        # Starting / 1
print(next(gen))                        # 2
print(next(gen))                        # 3
try:
    next(gen)                           # Finished, then StopIteration
except StopIteration:
    print("Generator exhausted")

for n in count_up(2):                   # for loop calls next() and handles StopIteration
    print(n, end=" ")
print()


# 2. Memory: list vs generator
big_list = [x * x for x in range(1_000_000)]
big_gen = (x * x for x in range(1_000_000))     # generator expression
print("List size:", sys.getsizeof(big_list), "bytes")      # ~8,000,000 bytes
print("Generator size:", sys.getsizeof(big_gen), "bytes")  # ~200 bytes
print(sum(big_gen))                             # 333332833333500000 (computed lazily)


# 3. Infinite generator (impossible with a list)
def id_generator():
    n = 1
    while True:
        yield f"ID-{n:03}"
        n += 1


ids = id_generator()
print(next(ids), next(ids), next(ids))  # ID-001 ID-002 ID-003


# 4. Reading data in batches (e.g. feeding documents to an embedding model)
def batch(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


docs = ["doc1", "doc2", "doc3", "doc4", "doc5"]
for b in batch(docs, 2):
    print(b)
# ['doc1', 'doc2']
# ['doc3', 'doc4']
# ['doc5']


# 5. Simulated LLM token streaming
def stream_response(text):
    for word in text.split():
        time.sleep(0.05)                # pretend network delay
        yield word + " "


for token in stream_response("Generators let you stream tokens as they arrive"):
    print(token, end="", flush=True)
print()


# 6. yield from: delegate to another iterable
def all_items():
    yield from [1, 2]
    yield from "ab"
    yield from count_up(1)


print(list(all_items()))                # Starting / Finished / [1, 2, 'a', 'b', 1]


# 7. Generator pipeline: each stage pulls from the previous one lazily
lines = ["error: disk", "info: ok", "error: net", "info: fine"]
errors = (line for line in lines if line.startswith("error"))
messages = (line.split(": ")[1].upper() for line in errors)
print(list(messages))                   # ['DISK', 'NET']
