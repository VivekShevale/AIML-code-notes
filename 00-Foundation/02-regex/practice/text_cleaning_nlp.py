r"""
Practice: Text Cleaning for NLP / ML
------------------------------------
Problem: Raw text (tweets, reviews, scraped pages) is noisy. Before feeding it to an
ML model or an LLM pipeline, clean it step by step:
1. Remove HTML tags
2. Remove URLs
3. Mask emails and phone numbers (privacy / PII)
4. Remove @mentions, keep hashtag words
5. Remove emojis and special characters
6. Collapse repeated characters ("sooooo" -> "soo")
7. Lowercase and normalize whitespace
8. Tokenize into words
"""

import re

raw = """<p>OMG!!! This laptop is sooooo GOOD 😍😍 #BestBuy #AI</p>
Contact me at rajesh.k@gmail.com or 9876543210.
@techguru check https://example.com/review?id=42   NOW!!!"""

# Compile once, reuse for many documents
HTML_TAG = re.compile(r"<[^>]+>")
URL      = re.compile(r"https?://\S+|www\.\S+")
EMAIL    = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE    = re.compile(r"(?:\+91[\s-]?)?\b[6-9]\d{9}\b")
MENTION  = re.compile(r"@\w+")
HASHTAG  = re.compile(r"#(\w+)")
REPEAT   = re.compile(r"(\w)\1{2,}")           # same char 3+ times
NON_TEXT = re.compile(r"[^a-zA-Z0-9<>\s]")     # keep letters, digits, <TAGS>, spaces
SPACES   = re.compile(r"\s+")


def clean_text(text: str) -> str:
    text = HTML_TAG.sub(" ", text)
    text = URL.sub(" ", text)
    text = text.lower()                        # lowercase BEFORE masking, so masks stay uppercase
    text = EMAIL.sub(" <EMAIL> ", text)        # mask email before removing @mentions
    text = PHONE.sub(" <PHONE> ", text)
    text = MENTION.sub(" ", text)
    text = HASHTAG.sub(r"\1", text)            # "#ai" -> "ai"
    text = REPEAT.sub(r"\1\1", text)           # "sooooo" -> "soo"
    text = NON_TEXT.sub(" ", text)             # drop emojis, punctuation
    return SPACES.sub(" ", text).strip()


def tokenize(text: str) -> list[str]:
    return re.findall(r"<[A-Z]+>|\w+", text)


cleaned = clean_text(raw)
print(cleaned)
# omg this laptop is soo good bestbuy ai contact me at <EMAIL> or <PHONE> check now

print(tokenize(cleaned))
# ['omg', 'this', 'laptop', 'is', 'soo', 'good', 'bestbuy', 'ai', 'contact', 'me',
#  'at', '<EMAIL>', 'or', '<PHONE>', 'check', 'now']

# Bonus: sentence splitting on . ! ? followed by space
para = "Regex is useful. Is it hard? Not really! Practice daily."
print(re.split(r"(?<=[.!?])\s+", para))
# ['Regex is useful.', 'Is it hard?', 'Not really!', 'Practice daily.']
