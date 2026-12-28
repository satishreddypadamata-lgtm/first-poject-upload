a = [-1, 0, 1, 2, -1, -4]
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        for k in range(j + 1, len(a)):
            if a[i] + a[j] + a[k] == 0:
                print(a[i], a[j], a[k])