# Check if two strings are rotations of each other

s1 = "abcd"
s2 = "cdab"

def are_rotations(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    return s2 in (s1 + s1)

s1 = "abcd"
s2 = "cdab"
print("Yes" if are_rotations(s1, s2) else "No")  