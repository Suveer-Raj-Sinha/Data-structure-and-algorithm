# Find the first non-repeating character in a string and return its index.
# If it does not exist, return -1.

def first_unique_char(s: str) -> int:
    char_count = {}
    
    # First pass: count the frequency of each character
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
        
    # Second pass: find the first character with a count of 1
    for i, char in enumerate(s):
        if char_count[char] == 1:
            return i
            
    return -1

# Example Usage
text = "algorithm"
print(first_unique_char(text))  # Output: 0 ('a' is the first unique character)

text2 = "aabbcc"
print(first_unique_char(text2)) # Output: -1 (No unique characters)