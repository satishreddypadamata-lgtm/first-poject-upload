a = [1, 2, 3, 4, 5]
target = 5
for i in range(len(a)):
    total = 0
    for j in range(i, len(a)):
        total += a[j]
        if total == target:
            print(a[i:j+1])