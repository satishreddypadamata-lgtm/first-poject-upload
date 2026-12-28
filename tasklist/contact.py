names = []
phones = []
while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Display Contacts")
    print("6. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        names.append(name)
        phones.append(phone)
        print("Contact added!")
    elif choice == 2:
        name = input("Enter name to search: ")
        if name in names:
            i = names.index(name)
            print("Phone:", phones[i])
        else:
            print("Contact not found!")
    elif choice == 3:
        name = input("Enter name to update: ")
        if name in names:
            i = names.index(name)
            phones[i] = input("Enter new phone number: ")
            print("Contact updated!")
        else:
            print("Contact not found!")
    elif choice == 4:
        name = input("Enter name to delete: ")
        if name in names:
            i = names.index(name)
            names.pop(i)
            phones.pop(i)
            print("Contact deleted!")
        else:
            print("Contact not found!")
    elif choice == 5:
        for i in range(len(names)):
            print(names[i], ":", phones[i])
    elif choice == 6:
        break
    else:
        print("Invalid choice!")
