balance = 0
while True:
    print("\n--- DIGITAL WALLET ---")
    print("1. Add Money")
    print("2. Spend Money")
    print("3. Check Balance")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        amount = float(input("Enter amount to add: "))
        balance += amount
        print("Money added successfully!")
    elif choice == 2:
        amount = float(input("Enter amount to spend: "))
        if amount <= balance:
            balance -= amount
            print("Payment successful!")
        else:
            print("Insufficient balance!")
    elif choice == 3:
        print("Your wallet balance is:", balance)
    elif choice == 4:
        print("Thank you for using Digital Wallet!")
        break
    else:
        print("Invalid choice!")