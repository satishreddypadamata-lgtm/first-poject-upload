numbers = [10, -5, 0, 20, -8, 0, 15]
positive = 0
negative = 0
zero = 0
for i in numbers:
    if i > 0:
        positive += 1
    elif i < 0:
        negative += 1
    else:
        zero += 1
print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zero values:", zero)