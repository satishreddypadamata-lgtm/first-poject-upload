descriptions = []
categories = []
amounts = []
n = int(input("Enter number of expenses: "))
for i in range(n):
    desc = input("Enter expense description: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    descriptions.append(desc)
    categories.append(category)
    amounts.append(amount)
total = 0
for amount in amounts:
    total += amount
print("\n--- Expense Report ---")
for i in range(n):
    print(descriptions[i], categories[i], amounts[i])
print("Total Spending:", total)
print("\nCategory-wise Total:")
for i in range(n):
    if categories[i] not in categories[:i]:
        category_total = 0
        for j in range(n):
            if categories[j] == categories[i]:
                category_total += amounts[j]
        print(categories[i], ":", category_total)
