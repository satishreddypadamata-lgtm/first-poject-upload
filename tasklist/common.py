a = [10, 20, 30, 40, 20]
b = [20, 30, 50, 60, 30]
c = []
for i in a:
    if i in b and i not in c:
        c.append(i)
print("Common elements:", c)