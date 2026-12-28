matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
for col in range(3):
    largest = matrix[0][col]
    for row in range(3):
        if matrix[row][col] > largest:
            largest = matrix[row][col]
    print(largest)