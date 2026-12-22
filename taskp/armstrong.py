n = int(input("Enter a number: "))
temp = n
power = len(str(n))
sum = 0
while n > 0:
    digit = n % 10
    sum = sum + digit ** power
    n = n // 10
if temp == sum:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
