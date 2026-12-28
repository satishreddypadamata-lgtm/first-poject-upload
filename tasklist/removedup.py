a = [10, 20, 10, 30, 20, 40]
b = []
for i in a:
    if i not in b:
        b.append(i)
print("Original list:", a)
print("After removing duplicates:", b)