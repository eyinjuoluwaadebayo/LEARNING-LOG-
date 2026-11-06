from contacts import (
    add_contact,
    delete_contact,
    load_contacts,
    save_contacts,
    search_for_person
)


def main():
    # Load saved contacts when the program starts
    contacts = load_contacts()

    while True:
        print("\\nCONTACT BOOK")
        print("1. Search for a contact")
        print("2. Add a contact")
        print("3. View all contacts")
        print("4. Delete a contact")
        print("5. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter the name to search for: ").strip()
            person = search_for_person(name, contacts)

            if person is None:
                print("Contact not found.")
            else:
                print(f"Name: {person['name']}")
                print(f"House: {person['house']}")
                print(f"Phone number: {person['phone_number']}")

        elif choice == "2":
            name = input("Enter the name: ").strip()
            house = input("Enter the house: ").strip()
            phone_number = input("Enter the phone number: ").strip()

            if not name or not house or not phone_number:
                print("All fields are required.")
                continue

            add_contact(name, house, phone_number, contacts)

            try:
                save_contacts(contacts)
                print("Contact added and saved.")
            except OSError:
                print("The contact was added in memory, but the file could not be saved.")

        elif choice == "3":
            if not contacts:
                print("There are no contacts yet.")
            else:
                for person in contacts:
                    print(
                        f"Name: {person['name']} | "
                        f"House: {person['house']} | "
                        f"Phone: {person['phone_number']}"
                    )

        elif choice == "4":
            name = input("Enter the name to delete: ").strip()

            if delete_contact(name, contacts):
                try:
                    save_contacts(contacts)
                    print("Contact deleted and changes saved.")
                except OSError:
                    print("The contact was deleted in memory, but the file could not be saved.")
            else:
                print("Contact not found.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
