# Given two arrays, find the elements that appear in both arrays.

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]
res = []

for i in a:
    if i in b and i not in res:
        res.append(i)

print(res)