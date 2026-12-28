products = []
stocks = []
while True:
    print("\n--- Inventory Tracker ---")
    print("1. Add Product")
    print("2. Display Products")
    print("3. Purchase Stock")
    print("4. Sell Product")
    print("5. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Enter product name: ")
        quantity = int(input("Enter stock quantity: "))
        products.append(name)
        stocks.append(quantity)
        print("Product added!")
    elif choice == 2:
        for i in range(len(products)):
            print(products[i], ":", stocks[i])
    elif choice == 3:
        name = input("Enter product name: ")
        qty = int(input("Enter purchase quantity: "))
        if name in products:
            i = products.index(name)
            stocks[i] += qty
            print("Stock updated!")
        else:
            print("Product not found!")
    elif choice == 4:
        name = input("Enter product name: ")
        qty = int(input("Enter sales quantity: "))
        if name in products:
            i = products.index(name)
            if qty <= stocks[i] and qty > 0:
                stocks[i] -= qty
                print("Sale completed!")
            else:
                print("Insufficient stock or invalid quantity!")
        else:
            print("Product not found!")
    elif choice == 5:
        break
    else:
        print("Invalid choice!")
