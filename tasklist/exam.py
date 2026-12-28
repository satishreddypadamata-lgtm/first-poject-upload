names = []
totals = []
averages = []
grades = []
n = int(input("Enter number of students: "))
subjects = int(input("Enter number of subjects: "))
for i in range(n):
    name = input("Enter student name: ")
    names.append(name)
    total = 0
    for j in range(subjects):
        mark = float(input("Enter subject mark: "))
        total += mark
    avg = total / subjects
    if avg >= 90:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    elif avg >= 35:
        grade = "D"
    else:
        grade = "Fail"
    totals.append(total)
    averages.append(avg)
    grades.append(grade)
print("\n--- Exam Results ---")
for i in range(n):
    rank = 1
    for j in range(n):
        if totals[j] > totals[i]:
            rank += 1
    print("\nName:", names[i])
    print("Total:", totals[i])
    print("Average:", averages[i])
    print("Grade:", grades[i])
    print("Rank:", rank)
