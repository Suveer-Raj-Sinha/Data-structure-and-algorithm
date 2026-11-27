# Find the first repeating character

s = "programming"

def first_repeating_char(s: str) -> str | None:
    seen = set()
    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)
    return None

s = "programming"
print(first_repeating_char(s))  # Output: r