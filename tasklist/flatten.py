a = [1, [2, 3], [4, 5], 6]
result = []
for i in a:
    if isinstance(i, list):
        for j in i:
            result.append(j)
    else:
        result.append(i)
print(result)