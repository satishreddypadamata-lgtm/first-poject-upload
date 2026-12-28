data = [10, "hello", 20, "python", 30, 40.5, "50"]
result = [x for x in data if isinstance(x, (int, float))]
print(result)