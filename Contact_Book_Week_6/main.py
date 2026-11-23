
contacts = [
    {"name": "Wisdom", "house": "Oguniyi", "phone_number": "08054522430"},
    {"name": "Samuel", "house": "Oguniyi", "phone_number": "08113159730"},
    {"name": "Funmi", "house": "Oguniyi", "phone_number": "09045850630"},
]


# 1. Search for a contact
def search_for_person(name, contacts):
    name = name.strip().title()

    for person in contacts:
        if person["name"] == name:
            return person

    return None


# 2. Add a contact
def add_contact(contacts, name, house, phone_number):
    new_contact = {
        "name": name.strip().title(),
        "house": house.strip().title(),
        "phone_number": phone_number.strip()
    }

    contacts.append(new_contact)


# 3. Ask a Yes/No question
def ask_yes_no(question):
    while True:
        answer = input(question).strip().title()

        if answer in ["Yes", "No"]:
            return answer

        print("Please enter Yes or No.")


# 4. Show one contact
def show_contact(contact):
    print("Name:", contact["name"])
    print("House:", contact["house"])
    print("Phone number:", contact["phone_number"])


# 5. Search workflow
def search_contact(contacts):
    name = input("Enter the person's name: ").strip()
    result = search_for_person(name, contacts)

    if result is not None:
        show_contact(result)
    else:
        print("Contact not found.")


# 6. Add workflow
def add_contact_workflow(contacts):
    name = input("Enter the person's name: ").strip()
    house = input("Enter the person's house: ").strip()
    phone_number = input("Enter the person's phone number: ").strip()

    add_contact(contacts, name, house, phone_number)
    print("Contact added successfully.")


# 7. View all contacts
def view_all_contacts(contacts):
    if not contacts:
        print("Your contact book is empty.")
        return

    for person in contacts:
        print("--------------------")
        show_contact(person)

    print("--------------------")
    print("Total contacts:", len(contacts))


# 8. Delete a contact
def delete_contact(contacts):
    name = input("Enter the name of the contact to delete: ").strip()
    result = search_for_person(name, contacts)

    if result is not None:
        contacts.remove(result)
        print("Contact deleted successfully.")
    else:
        print("Contact not found.")


# 9. Main menu
def main(contacts):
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


main(contacts)
