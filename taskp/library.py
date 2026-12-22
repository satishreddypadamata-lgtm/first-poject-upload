print("----- LIBRARY FINE CALCULATOR -----")
days = int(input("Enter late return days: "))
if days <= 0:
    fine = 0
elif days <= 5:
    fine = days * 2
elif days <= 10:
    fine = days * 5
else:
    fine = days * 10
print("\n----- FINE DETAILS -----")
print("Late Return Days:", days)
print("Total Fine: Rs.", fine)
