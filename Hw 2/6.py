contacts = {}

while True:
    print("\n1 Add  2 Update  3 Delete  4 Search  5 Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts[name] = phone

    elif choice == "2":
        name = input("Name: ")
        contacts[name] = input("New phone: ")

    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
            print("Deleted")
        else:
            print("Not found")

    elif choice == "4":
        name = input("Name: ")
        print(contacts.get(name, "Not found"))

    elif choice == "5":
        break
