a = [1, 2, 3, 4, 2, 5]
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] == a[j]:
            print("Duplicate number:", a[i])
            break