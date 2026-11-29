# Find the intersection of two arrays

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

def array_intersection(a: list[int], b: list[int]) -> list[int]:
    b_set = set(b)
    seen = set()
    result = []
    for x in a:
        if x in b_set and x not in seen:
            result.append(x)
            seen.add(x)
    return result

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]
print(array_intersection(a, b))  # Output: [3, 4, 5]