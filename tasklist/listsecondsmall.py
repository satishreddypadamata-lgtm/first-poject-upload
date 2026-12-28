numbers = [10, 25, 5, 40, 25, 15]
smallest = second = None
for i in numbers:
    if smallest is None or i < smallest:
        second = smallest
        smallest = i
    elif i != smallest and (second is None or i < second):
        second = i
print("Second smallest value:", second)