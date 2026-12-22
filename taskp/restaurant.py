amount = float(input("Enter order amount: "))
if amount > 2000:
    discount = amount * 0.20
elif amount > 1000:
    discount = amount * 0.10
else:
    discount = 0
total = amount - discount
print("Order Amount:", amount)
print("Discount:", discount)
print("Final Bill:", total)