n = int(input("Enter a number: "))
for i in range(10):
    count = str(n).count(str(i))
    if count > 0:
        print(i, "=", count)