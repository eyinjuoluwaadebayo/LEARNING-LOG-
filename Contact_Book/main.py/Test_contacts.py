
from contacts import (
    load_contacts,
    save_contacts,
    search_for_person,
    add_contact,
    delete_contact
)


def main():
    contacts = load_contacts()

    while True:
        print("\nCONTACT BOOK")
        print("1. Search for a contact")
        print("2. Add a contact")
        print("3. View all contacts")
        print("4. Delete a contact")
        print("5. Exit")

        option = input("Choose an option (1-5): ").strip()

        if option == "1":
            name = input("Enter the name to search for: ").strip()

            person = search_for_person(name, contacts)

            if person is not None:
                print("\nContact found:")
                print("Name:", person["name"])
                print("House:", person["house"])
                print("Phone number:", person["phone_number"])
            else:
                print("Contact not found.")

        elif option == "2":
            name = input("Enter name: ").strip()
            house = input("Enter house: ").strip()
            phone_number = input("Enter phone number: ").strip()

            person = add_contact(name, house, phone_number, contacts)
            save_contacts(contacts)

            print("Contact added successfully.")
            print(person)

        elif option == "3":
            if not contacts:
                print("Your contact book is empty.")
            else:
                print("\nSAVED CONTACTS")

                for person in contacts:
                    print("--------------------")
                    print("Name:", person["name"])
                    print("House:", person["house"])
                    print("Phone number:", person["phone_number"])

        elif option == "4":
            name = input("Enter the name to delete: ").strip()

            deleted = delete_contact(name, contacts)

            if deleted:
                save_contacts(contacts)
                print("Contact deleted successfully.")
            else:
                print("Contact not found.")

        elif option == "5":
            save_contacts(contacts)
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose between 1 and 5.")


if __name__ == "__main__":
    main()

