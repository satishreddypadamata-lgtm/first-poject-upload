balance = float(input("enter balance :"))
amount = int(input("Enter withdrawal amount: "))
if amount <= 0:
    print("Invalid amount")
elif amount % 100 != 0:
    print("Enter amount in multiples of 100")
elif amount <= balance:
    balance = balance - amount
    print("Withdrawal Successful")
    print("Remaining balance:", balance)
else:
    print("Insufficient Balance")