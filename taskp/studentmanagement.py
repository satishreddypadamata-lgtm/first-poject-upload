
m1 = int(input("Enter 1st subject marks: "))
m2 = int(input("Enter 2nd subject marks: "))
m3 = int(input("Enter 3rd subject marks: "))
m4 = int(input("Enter 4th subject marks: "))
m5 = int(input("Enter 5th subject marks: "))
total = m1 + m2 + m3 + m4 + m5
avg = total / 5
print("Total Marks:", total)
print("Average:", avg)
if min(m1, m2, m3, m4, m5) < 35:
    print("Grade: F")
    print("Result: Fail")
elif avg >= 90:
    print("Grade: A")
    print("Result: Pass")
elif avg >= 75:
    print("Grade: B")
    print("Result: Pass")
elif avg >= 60:
    print("Grade: C")
    print("Result: Pass")
else:
    print("Grade: D")
    print("Result: Pass")
