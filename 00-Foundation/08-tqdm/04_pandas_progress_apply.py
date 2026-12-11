"""
Topic: tqdm with pandas
-----------------------
DataFrame.apply() on a big table can take minutes with no feedback.
tqdm.pandas() adds progress versions of the pandas methods:

    from tqdm import tqdm
    tqdm.pandas(desc="Cleaning")
    df["clean"] = df["text"].progress_apply(clean_text)    # instead of .apply
    df.groupby("city").progress_apply(func)
    df["x"].progress_map(func)

Bars go to stderr; times in the sample bars vary per run ("e.g.").
"""

import re
import sys
import time

from tqdm import tqdm

try:
    import pandas as pd
except ImportError:
    sys.exit("This example needs pandas: pip install pandas")

# 1. Register tqdm with pandas (call once)
tqdm.pandas(desc="Cleaning")

reviews = [
    "GREAT laptop!!! Battery lasts all day :)",
    "Terrible service... never again",
    "Okay product, fast delivery",
    "Loved it!!! 10/10",
] * 50
names = ["Rajesh", "Ramesh", "Ram", "Suresh", "Yogesh"] * 40
df = pd.DataFrame({"user": names, "review": reviews})


def clean_text(text: str) -> str:
    time.sleep(0.005)                           # pretend this is slow (e.g. NLP model)
    return re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()


# 2. progress_apply on a Series
df["clean"] = df["review"].progress_apply(clean_text)
# e.g. Cleaning: 100%|██████████| 200/200 [00:01<00:00, 190.6it/s]
print(df.loc[0, "clean"])                       # great laptop battery lasts all day

# 3. progress_map works the same way for element-wise mapping
tqdm.pandas(desc="Counting words")
df["n_words"] = df["clean"].progress_map(lambda t: len(t.split()))
print(df["n_words"].head(4).tolist())           # [6, 4, 4, 3]

# 4. On rows (axis=1)
tqdm.pandas(desc="Scoring rows")
df["score"] = df.progress_apply(lambda row: row["n_words"] * (2 if "loved" in row["clean"] else 1), axis=1)
print(df["score"].head(4).tolist())             # [6, 4, 4, 6]

# 5. On groups
tqdm.pandas(desc="Per user")
avg_words = df.groupby("user")["n_words"].progress_apply(lambda s: round(s.mean(), 2))
print(avg_words.to_dict())
# {'Rajesh': 4.25, 'Ram': 4.25, 'Ramesh': 4.25, 'Suresh': 4.25, 'Yogesh': 4.25}
# (every user got each of the 4 reviews equally often)
