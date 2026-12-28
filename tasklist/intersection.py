a = [1, 2, 2, 3, 4]
b = [2, 2, 4, 5]
result = []
for i in a:
    if i in b:
        result.append(i)
        b.remove(i)
print(result)