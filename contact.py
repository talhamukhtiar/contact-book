# Empty Dictionary 
contacts = {}

while True:
    print("\n Contact Book App")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contact")
    print("7. Exit")

    choice = input("Enter Your choice= ")

    # Create Contact
    if choice == "1":
        name = input("Enter Your Name = ")
        if name in contacts:
            print(f"Contact name {name} already exists!")
        else:
            age = input("Enter Your Age = ")
            email = input("Enter Your Email = ")
            number = input("Enter Your Phone Number = ")

            contacts[name] = {"age": int(age), "email": email, "mobile": number}
            print(f"Contact {name} has been added successfully!")

    # View Contact
    elif choice == "2":
        name = input("Enter Contact Name to View = ")
        if name in contacts:
            contact = contacts[name]
            print(f"Name: {name}, Age: {contact['age']}, Email: {contact['email']}, Number: {contact['mobile']}")
        else:
            print("Contact not found.")

    # Update Contact
    elif choice == "3":
        name = input("Enter Name to Update Contact = ")
        if name in contacts:
            age = input("Enter Updated Age = ")
            email = input("Enter Updated Email = ")
            number = input("Enter Updated Phone Number = ")

            contacts[name] = {"age": int(age), "email": email, "mobile": number}
            print(f"Contact {name} updated successfully!")
        else:
            print("Contact Not Found!")

    # Delete Contact
    elif choice == "4":
        name = input("Enter Contact Name to Delete = ")
        if name in contacts:
            del contacts[name]
            print(f"Contact {name} has been deleted successfully.")
        else:
            print("Contact Not Found.")

    # Search Contact
    elif choice == "5":
        search_name = input("Enter Name to Search = ")
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found → Name: {name}, Age: {contact['age']}, Number: {contact['mobile']}, Email: {contact['email']}")
                found = True

        if not found:
            print("No contact found with that name.")

    # Count Contacts
    elif choice == "6":
        print(f"Total Contacts: {len(contacts)}")

    # Exit
    elif choice == "7":
        print("Goodbye... Closing the Program.")
        break

    else:
        print("Invalid Input!")
