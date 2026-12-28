a = [2, 4, 6, 8, 10, 12]
target = 14
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == target:
            print(a[i], a[j])