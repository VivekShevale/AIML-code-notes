"""
Topic: collections.deque (double-ended queue)
---------------------------------------------
A list-like container with FAST appends and pops from BOTH ends.

| Operation          | list           | deque          |
|--------------------|----------------|----------------|
| append / pop right | O(1)           | O(1)           |
| insert / pop LEFT  | O(n) (slow)    | O(1) (fast)    |
| index access d[i]  | O(1)           | O(n) in middle |

Use deque for queues (FIFO), stacks, sliding windows and "keep the last N items".
"""

from collections import deque

# 1. Create and add on both ends
d = deque([2, 3])
d.append(4)                 # right
d.appendleft(1)             # left
print(d)                    # deque([1, 2, 3, 4])

# 2. Remove from both ends
print(d.pop())              # 4
print(d.popleft())          # 1
print(d)                    # deque([2, 3])

# 3. extend / extendleft (extendleft reverses order!)
d.extend([4, 5])
d.extendleft([1, 0])
print(d)                    # deque([0, 1, 2, 3, 4, 5])

# 4. rotate: positive = right, negative = left
d.rotate(2)
print(d)                    # deque([4, 5, 0, 1, 2, 3])
d.rotate(-2)
print(d)                    # deque([0, 1, 2, 3, 4, 5])

# 5. maxlen: automatically drops old items (keep last N)
recent = deque(maxlen=3)
for msg in ["hi", "how are you", "fine", "bye"]:
    recent.append(msg)
print(recent)               # deque(['how are you', 'fine', 'bye'], maxlen=3)

# 6. Queue (FIFO): first in, first out
queue = deque()
queue.append("task1")
queue.append("task2")
print(queue.popleft())      # task1

# 7. Stack (LIFO): last in, first out
stack = deque()
stack.append("page1")
stack.append("page2")
print(stack.pop())          # page2

# 8. Practical: chatbot memory keeps only the last 4 messages
chat_history = deque(maxlen=4)
for i in range(1, 7):
    chat_history.append(f"msg{i}")
print(list(chat_history))   # ['msg3', 'msg4', 'msg5', 'msg6']

# 9. Sliding window moving average
window, averages = deque(maxlen=3), []
for x in [10, 20, 30, 40, 50]:
    window.append(x)
    averages.append(sum(window) / len(window))
print(averages)             # [10.0, 15.0, 20.0, 30.0, 40.0]
