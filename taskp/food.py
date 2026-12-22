print("----- ONLINE FOOD ORDERING -----")
print("\nFood Menu")
print("1. Pizza - Rs. 150")
print("2. Burger - Rs. 100")
print("3. Biryani - Rs. 200")
print("4. Ice Cream - Rs. 80")
print("5. Exit")
total = 0
while True:
    choice = int(input("\nSelect food item (1-5): "))
    if choice == 5:
        break
    if choice == 1:
        name = "Pizza"
        price = 150
    elif choice == 2:
        name = "Burger"
        price = 100
    elif choice == 3:
        name = "Biryani"
        price = 200
    elif choice == 4:
        name = "Ice Cream"
        price = 80
    else:
        print("Invalid Choice")
        continue
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Invalid Quantity")
        continue
    amount = price * quantity
    total = total + amount
    print(name, "Amount: Rs.", amount)
print("\n----- FINAL BILL -----")
print("Total Bill: Rs.", total)
print("Thank you for ordering!")
