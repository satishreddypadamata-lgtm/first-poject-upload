a = [10, -5, 20, -2, 30, -8]
b = []
for i in a:
    if i < 0:
        b.append(i)
for i in a:
    if i >= 0:
        b.append(i)
print(b)