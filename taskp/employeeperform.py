name = input("Enter employee name: ")
attendance = float(input("Enter attendance percentage: "))
completion = float(input("Enter task completion percentage: "))
score = float(input("Enter performance score (out of 100): "))
print("\n--- EMPLOYEE PERFORMANCE REPORT ---")
print("Employee Name:", name)
print("Attendance:", attendance, "%")
print("Task Completion:", completion, "%")
print("Performance Score:", score)
if attendance > 100 or attendance < 0 or completion > 100 or completion < 0 or score > 100 or score < 0:
    print("Invalid input! Enter values between 0 and 100.")
else:
    average = (attendance + completion + score) / 3
    print("Average Performance:", average, "%")
    if average >= 90:
        print("Grade: Excellent")
    elif average >= 75:
        print("Grade: Very Good")
    elif average >= 60:
        print("Grade: Good")
    elif average >= 40:
        print("Grade: Average")
    else:
        print("Grade: Needs Improvement")
    print("Report Generated Successfully!")