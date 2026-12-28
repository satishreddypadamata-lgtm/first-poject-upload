tasks = []
completed = []
while True:
    print("\n--- To-Do List Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        task = input("Enter task: ")
        tasks.append(task)
        completed.append(False)
        print("Task added successfully!")
    elif choice == 2:
        print("\n--- Task List ---")
        for i in range(len(tasks)):
            status = "Completed" if completed[i] else "Pending"
            print(i + 1, tasks[i], "-", status)
    elif choice == 3:
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            completed[num - 1] = True
            print("Task completed!")
        else:
            print("Invalid task number!")
    elif choice == 4:
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            completed.pop(num - 1)
            print("Task deleted!")
        else:
            print("Invalid task number!")
    elif choice == 5:
        print("Program ended!")
        break
    else:
        print("Invalid choice!")
