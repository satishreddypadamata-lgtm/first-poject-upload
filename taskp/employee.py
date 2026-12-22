basic = float(input("Enter basic salary: "))
hra = basic * 0.20
da = basic * 0.10
pf = basic * 0.12
gross = basic + hra + da
deductions = pf
net = gross - deductions
print("HRA:", hra)
print("DA:", da)
print("PF:", pf)
print("Gross Salary:", gross)
print("Total Deductions:", deductions)
print("Net Salary:", net)
