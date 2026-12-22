print("----- BANK INTEREST CALCULATOR -----")
p = float(input("Enter principal amount: "))
r = float(input("Enter interest rate: "))
t = float(input("Enter time in years: "))
si = (p * r * t) / 100
ci = p * (1 + r / 100) ** t - p
print("\n----- INTEREST DETAILS -----")
print("Principal Amount:", p)
print("Simple Interest:", si)
print("Compound Interest:", round(ci, 2))
print("Simple Interest Total:", p + si)
print("Compound Interest Total:", round(p + ci, 2))
