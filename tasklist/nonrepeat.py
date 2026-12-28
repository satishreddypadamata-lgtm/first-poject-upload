a = [4, 5, 1, 2, 1, 4]
for i in a:
    if a.count(i) == 1:
        print("First non-repeating element:", i)
        break