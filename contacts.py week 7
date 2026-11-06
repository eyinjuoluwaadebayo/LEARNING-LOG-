import json


def load_contacts(filename="contacts.json"):
    """Load contacts from a JSON file."""
    try:
        with open(filename, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        # The file does not exist yet, so start with an empty contact list.
        return []

    except json.JSONDecodeError:
        # The file exists but does not contain valid JSON.
        print("Warning: contacts.json is not valid JSON. Starting with an empty list.")
        return []


def save_contacts(contacts, filename="contacts.json"):
    """Save the contact list to a JSON file."""
    with open(filename, "w") as file:
        json.dump(contacts, file, indent=4)


def search_for_person(name, contacts):
    """Return the matching contact, or None if it is not found."""
    for person in contacts:
        if person["name"].lower() == name.lower():
            return person

    return None


def add_contact(name, house, phone_number, contacts):
    """Add a contact to the list and return the new contact."""
    person = {
        "name": name,
        "house": house,
        "phone_number": phone_number
    }

    contacts.append(person)
    return person


def delete_contact(name, contacts):
    """Delete a contact by name. Return True if deleted, otherwise False."""
    person = search_for_person(name, contacts)

    if person is None:
        return False

    contacts.remove(person)
    return True
