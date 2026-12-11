"""
Practice: Word and Sentence Counter
-----------------------------------
Read data/sample.txt and count lines, words, sentences and characters,
then find the most frequent words.

Sentence = text ending with '.', '!' or '?'.
"""

from collections import Counter
from pathlib import Path

FILE = Path(__file__).parent.parent / "data" / "sample.txt"

with open(FILE, encoding="utf-8") as f:
    text = f.read()

lines = text.splitlines()
words = text.split()
sentences = sum(text.count(mark) for mark in ".!?")
chars_with_spaces = len(text)
chars_without_spaces = len(text.replace(" ", "").replace("\n", ""))

print("Lines      :", len(lines))               # Lines      : 3
print("Words      :", len(words))               # Words      : 29
print("Sentences  :", sentences)                # Sentences  : 5
print("Characters :", chars_with_spaces)        # Characters : 178 (including spaces/newlines)
print("Chars (no spaces):", chars_without_spaces)

# Most common words (lowercase, punctuation removed)
clean = [w.strip(".,!?").lower() for w in words]
print("Top 3 words:", Counter(clean).most_common(3))    # [('is', 4), ('it', 2), ...]

# Longest word
print("Longest word:", max(clean, key=len))             # Longest word: programming
