numbers = [10, 25, 5, 40, 25, 15]
largest = second = None
for i in numbers:
    if largest is None or i > largest:
        second = largest
        largest = i
    elif i != largest and (second is None or i > second):
        second = i
print("Second largest value:", second)