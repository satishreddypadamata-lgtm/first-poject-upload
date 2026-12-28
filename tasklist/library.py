titles = []
authors = []
availability = []
while True:
    print("\n--- Library Book Manager ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Books")
    print("6. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        titles.append(title)
        authors.append(author)
        availability.append(True)
        print("Book added!")
    elif choice == 2:
        title = input("Enter book title: ")
        if title in titles:
            i = titles.index(title)
            print("Author:", authors[i])
            if availability[i]:
                print("Available")
            else:
                print("Issued")
        else:
            print("Book not found!")
    elif choice == 3:
        title = input("Enter book title: ")
        if title in titles:
            i = titles.index(title)
            if availability[i]:
                availability[i] = False
                print("Book issued!")
            else:
                print("Book already issued!")
        else:
            print("Book not found!")
    elif choice == 4:
        title = input("Enter book title: ")
        if title in titles:
            i = titles.index(title)
            if not availability[i]:
                availability[i] = True
                print("Book returned!")
            else:
                print("Book is already available!")
        else:
            print("Book not found!")
    elif choice == 5:
        for i in range(len(titles)):
            status = "Available" if availability[i] else "Issued"

            print(titles[i], "-", authors[i], "-", status)
    elif choice == 6:
        break
    else:
        print("Invalid choice!")
