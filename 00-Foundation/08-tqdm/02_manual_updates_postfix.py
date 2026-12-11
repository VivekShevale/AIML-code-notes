"""
Topic: Manual Updates, set_postfix and tqdm.write
-------------------------------------------------
When work doesn't come from a simple loop, create the bar yourself and move it:

    with tqdm(total=100, desc="Uploading") as pbar:
        pbar.update(10)                          # advance by 10 steps
        pbar.set_description("Step 2")           # change the label
        pbar.set_postfix(loss=0.31, acc=0.92)    # live values at the end of the bar

tqdm.write("msg") prints a message ABOVE the bar without breaking it (plain print() can mess it up).
Bars go to stderr; times in the sample bars vary per run ("e.g.").
"""

import random
import time

from tqdm import tqdm

random.seed(0)

# 1. Manual update with uneven step sizes (e.g. chunks of a file)
chunks = [120, 300, 80, 500]
with tqdm(total=sum(chunks), desc="Uploading", unit="KB") as pbar:
    for size in chunks:
        time.sleep(0.1)
        pbar.update(size)
print("1. uploaded", sum(chunks), "KB")         # 1. uploaded 1000 KB
# e.g. Uploading: 100%|██████████| 1000/1000 [00:00<00:00, 2480.31KB/s]

# 2. Training loop with live loss / accuracy
loss, acc = 2.0, 0.10
history = []
with tqdm(total=40, desc="Training", unit="batch") as pbar:
    for step in range(40):
        time.sleep(0.03)
        loss *= 0.93                            # pretend the model improves
        acc = min(0.99, acc + 0.02)
        history.append(loss)
        pbar.set_postfix(loss=f"{loss:.3f}", acc=f"{acc:.2f}")
        pbar.update(1)
print(f"2. final loss={history[-1]:.3f} acc={acc:.2f}")    # 2. final loss=0.110 acc=0.90
# e.g. Training: 100%|██████████| 40/40 [00:01<00:00, 31.2batch/s, loss=0.110, acc=0.90]

# 3. Changing the description while running (stages of a pipeline)
stages = ["Downloading", "Extracting", "Tokenizing", "Saving"]
with tqdm(total=len(stages)) as pbar:
    for stage in stages:
        pbar.set_description(stage)
        time.sleep(0.15)
        pbar.update(1)
print("3. pipeline done")                       # 3. pipeline done
# e.g. Saving: 100%|██████████| 4/4 [00:00<00:00, 6.62it/s]

# 4. tqdm.write: log messages without breaking the bar
failed = []
for item in tqdm(range(15), desc="Validating"):
    time.sleep(0.02)
    if item % 6 == 5:
        failed.append(item)
        tqdm.write(f"   warning: item {item} failed validation")
print("4. failed items:", failed)               # 4. failed items: [5, 11]
#    warning: item 5 failed validation
#    warning: item 11 failed validation
# e.g. Validating: 100%|██████████| 15/15 [00:00<00:00, 48.9it/s]

# 5. A bar without a known total: shows count and speed only
pbar = tqdm(desc="Streaming tokens", unit="tok")
for _ in range(random.randint(30, 60)):
    time.sleep(0.005)
    pbar.update(1)
pbar.close()                                    # always close a bar you created without `with`
print("5. tokens:", pbar.n)                     # 5. tokens: 57
# e.g. Streaming tokens: 57tok [00:00, 180.2tok/s]
