# Find the first non-repeating word

from collections import Counter

words = ["apple", "banana", "apple", "orange", "banana", "grape"]

def first_non_repeating_word(words: list[str]) -> str | None:
    counts = Counter(words)
    for word in words:
        if counts[word] == 1:
            return word
    return None

words = ["apple", "banana", "apple", "orange", "banana", "grape"]
print(first_non_repeating_word(words))  # Output: orange