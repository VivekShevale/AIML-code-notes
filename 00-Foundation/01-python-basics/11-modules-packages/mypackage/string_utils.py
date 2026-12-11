"""string_utils: simple string helpers (a module inside mypackage)."""


def is_palindrome(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def word_count(text):
    return len(text.split())


def reverse_words(text):
    return " ".join(reversed(text.split()))


if __name__ == "__main__":
    print(is_palindrome("Madam"), word_count("hello big world"))   # True 3
