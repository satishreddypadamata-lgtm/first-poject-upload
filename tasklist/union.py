a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
result = []
for i in a + b:
    if i not in result:
        result.append(i)
print(result)