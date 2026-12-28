a = [2, -4, 3, 5, -2, 6, -8]
maximum = a[0]
for i in range(len(a)):
    total = 0
    for j in range(i, len(a)):
        total += a[j]
        if total > maximum:
            maximum = total
print("Maximum sum:", maximum)