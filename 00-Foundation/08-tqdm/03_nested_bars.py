"""
Topic: Nested Progress Bars
---------------------------
Two loops inside each other (epochs -> batches) can each have a bar.

    for epoch in tqdm(range(3), desc="Epochs", position=0):
        for batch in tqdm(range(50), desc="Batches", position=1, leave=False):
            ...

- position : which line the bar is drawn on (0 = top)
- leave=False on the INNER bar: it is cleared after each epoch, so you don't get a new line
  per epoch; the outer bar stays.
Bars go to stderr; times in the sample bars vary per run ("e.g.").
"""

import time

from tqdm import tqdm

EPOCHS, BATCHES = 3, 25

# 1. Epochs x batches, like a training loop
epoch_losses = []
for epoch in tqdm(range(1, EPOCHS + 1), desc="Epochs", position=0):
    running = 0.0
    for batch in tqdm(range(BATCHES), desc=f"Epoch {epoch}", position=1, leave=False):
        time.sleep(0.01)
        running += 1.0 / (epoch * (batch + 1))  # fake loss
    epoch_losses.append(round(running / BATCHES, 4))
    tqdm.write(f"epoch {epoch}: avg loss {epoch_losses[-1]}")
# epoch 1: avg loss 0.1526
# epoch 2: avg loss 0.0763
# epoch 3: avg loss 0.0509
# e.g. Epochs: 100%|██████████| 3/3 [00:01<00:00,  2.80it/s]
print("1. losses:", epoch_losses)               # 1. losses: [0.1526, 0.0763, 0.0509]

# 2. Outer bar over files, inner bar over lines of each file
files = {"train.csv": 30, "valid.csv": 10, "test.csv": 15}
total_lines = 0
with tqdm(files.items(), desc="Files", position=0) as outer:
    for name, n_lines in outer:
        outer.set_postfix(file=name)
        for _ in tqdm(range(n_lines), desc=name, position=1, leave=False, unit="line"):
            time.sleep(0.005)
            total_lines += 1
print("2. total lines:", total_lines)           # 2. total lines: 55
# e.g. Files: 100%|██████████| 3/3 [00:00<00:00,  9.80it/s, file=test.csv]
