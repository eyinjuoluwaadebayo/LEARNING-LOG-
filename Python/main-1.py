from contacts import (
    search_contact,
    add_contact_workflow,
    view_all_contacts,
    delete_contact,
)

# The contact list stays in this file.
# main() passes it to the functions in contacts.py when needed.
contacts = [
    {"name": "Wisdom", "house": "Oguniyi", "phone_number": "08000000001"},
    {"name": "Samuel", "house": "Oguniyi", "phone_number": "08000000002"},
    {"name": "Funmi", "house": "Oguniyi", "phone_number": "08000000003"},
]


def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Search for a contact")
        print("2. Add a contact")
        print("3. View all contacts")
        print("4. Delete a contact")
        print("5. Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            search_contact(contacts)

        elif choice == "2":
            add_contact_workflow(contacts)

        elif choice == "3":
            view_all_contacts(contacts)

        elif choice == "4":
            delete_contact(contacts)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
