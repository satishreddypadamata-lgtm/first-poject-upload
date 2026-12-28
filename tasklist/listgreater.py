numbers = [10, 20, 30, 40, 50]
n = int(input("Enter a number: "))
count = 0
for i in numbers:
    if i > n:
        count += 1
print("Count of values greater than", n, "is:", count)