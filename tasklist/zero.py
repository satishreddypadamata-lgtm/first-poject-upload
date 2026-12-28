a = [0, 10, 0, 20, 30, 0, 40]
b = []
for i in a:
    if i != 0:
        b.append(i)
for i in a:
    if i == 0:
        b.append(i)
print(b)