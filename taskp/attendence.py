print("----- EMPLOYEE ATTENDANCE SYSTEM -----")
total_days = int(input("Enter total working days: "))
present_days = int(input("Enter present days: "))
absent_days = total_days - present_days
percentage = (present_days / total_days) * 100
print("\n----- ATTENDANCE REPORT -----")
print("Total Working Days:", total_days)
print("Present Days:", present_days)
print("Absent Days:", absent_days)
print("Attendance Percentage:", round(percentage, 2), "%")
if percentage >= 75:
    print("Attendance Status: Eligible")
else:
    print("Attendance Status: Not Eligible")
