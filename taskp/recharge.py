print("----- MOBILE RECHARGE PLANS -----")
print("1. Rs. 199 - 28 Days")
print("2. Rs. 299 - 28 Days")
print("3. Rs. 599 - 56 Days")
print("4. Rs. 799 - 84 Days")
choice = int(input("Select your plan (1-4): "))
if choice == 1:
    amount = 199
    days = 28
elif choice == 2:
    amount = 299
    days = 28
elif choice == 3:
    amount = 599
    days = 56
elif choice == 4:
    amount = 799
    days = 84
else:
    amount = 0
if amount > 0:
    print("Recharge Successful!")
    print("Plan Amount: Rs.", amount)
    print("Validity:", days, "Days")
else:
    print("Invalid Plan Selection")
