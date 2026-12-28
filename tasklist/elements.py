a = [10, 20, 30, 40, 50]
b = [20, 40]
c = []
for i in a:
    if i not in b:
        c.append(i)
print("Elements:", c)