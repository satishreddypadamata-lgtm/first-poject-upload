a = [1, 2, 3, 2, 4, 5, 6, 1]
current = [a[0]]
longest = []
for i in range(1, len(a)):
    if a[i] > a[i - 1]:
        current.append(a[i])
    else:
        if len(current) > len(longest):
            longest = current
        current = [a[i]]
if len(current) > len(longest):
    longest = current
print("Longest run:", longest)