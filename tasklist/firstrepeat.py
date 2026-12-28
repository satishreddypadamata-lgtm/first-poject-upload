a = [10, 5, 3, 4, 3, 5, 6]
for i in a:
    if a.count(i) > 1:
        print("First repeating element:", i)
        break