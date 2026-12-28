names = []
marks = []
while True:
    print("\n--- Student Marks Manager ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Calculate Class Average")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Enter student name: ")
        mark = float(input("Enter student marks: "))
        names.append(name)
        marks.append(mark)
        print("Student added successfully!")
    elif choice == 2:
        print("\nStudent Records:")
        for i in range(len(names)):
            print(names[i], ":", marks[i])
    elif choice == 3:
        if len(marks) > 0:
            total = 0
            for mark in marks:
                total += mark
            average = total / len(marks)
            print("Class Average:", average)
        else:
            print("No student records available.")
    elif choice == 4:
        print("Program ended.")
        break
    else:
        print("Invalid choice!")
