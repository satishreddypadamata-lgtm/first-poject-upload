names = []
salaries = []
n = int(input("Enter number of employees: "))
for i in range(n):
    name = input("Enter employee name: ")
    salary = float(input("Enter salary: "))
    names.append(name)
    salaries.append(salary)
total = 0
for salary in salaries:
    total += salary
average = total / n
highest = salaries[0]
lowest = salaries[0]
for salary in salaries:
    if salary > highest:
        highest = salary
    if salary < lowest:
        lowest = salary
print("\n--- Employee Salary Report ---")
print("Total Salary:", total)
print("Average Salary:", average)
print("Highest Salary:", highest)
print("Lowest Salary:", lowest)
print("\nEmployees Above Average:")
for i in range(n):
    if salaries[i] > average:
        print(names[i], ":", salaries[i])
