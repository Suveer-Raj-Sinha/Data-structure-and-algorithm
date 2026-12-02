# Given two arrays, combine them into one array containing all unique elements from both arrays.

a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
res = []

for i in a + b:
    if i not in res:
        res.append(i)

print(res)