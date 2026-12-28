l1 = [10, 15, 20, 25, 30, 35]
even = 0
odd = 0
for i in l1:
    if i % 2 == 0:
        even += 1
        print("Even numbers count:", even)
        print(i)
    else:
        odd += 1
        print("Odd numbers count:", odd)
        print(i)