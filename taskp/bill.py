n = int(input("Enter number of products: "))

subtotal = 0

for i in range(n):
    price = float(input("Enter product price: "))
    qty = int(input("Enter quantity: "))

    subtotal = subtotal + (price * qty)

if subtotal >= 5000:
    discount = subtotal * 0.10
else:
    discount = subtotal * 0.05

final_bill = subtotal - discount

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final Bill:", final_bill)
