marks = int(input("Enter student marks: "))

if marks >= 35 and marks <= 100:
    print("Student Passed")
elif marks >= 0 and marks < 35:
    print("Student Failed")
else:
    print("Invalid Marks")