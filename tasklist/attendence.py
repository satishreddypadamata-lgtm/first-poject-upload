names = []
attendance = []
n = int(input("Enter number of students: "))
days = int(input("Enter number of days: "))
for i in range(n):
    name = input("Enter student name: ")
    names.append(name)
    present = 0
    for j in range(days):
        status = input("Enter P for Present or A for Absent: ")
        if status.upper() == "P":
            present += 1
    attendance.append(present)
print("\n--- Attendance Report ---")
for i in range(n):
    percentage = (attendance[i] / days) * 100
    print("Name:", names[i])
    print("Present:", attendance[i])
    print("Absent:", days - attendance[i])
    print("Attendance:", percentage, "%")
