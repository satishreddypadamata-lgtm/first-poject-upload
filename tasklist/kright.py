a = [10, 20, 30, 40, 50]
k = 2
k = k % len(a)
b = a[-k:] + a[:-k]
print(b)