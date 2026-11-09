
from contacts import (
    load_contacts,
    save_contacts,
    search_for_person,
    add_contact,
    delete_contact
)


def test_load_contacts_file_not_found(tmp_path):
    filename = tmp_path / "missing_contacts.json"

    contacts = load_contacts(filename)

    assert contacts == []


def test_save_and_load_contacts(tmp_path):
    filename = tmp_path / "contacts.json"

    contacts = [
        {
            "name": "Wisdom",
            "house": "Oguniyi",
            "phone_number": "08000000001"
        }
    ]

    save_contacts(contacts, filename)
    loaded_contacts = load_contacts(filename)

    assert loaded_contacts == contacts


def test_search_for_person():
    contacts = [
        {
            "name": "Samuel",
            "house": "Oguniyi",
            "phone_number": "08000000002"
        }
    ]

    person = search_for_person("samuel", contacts)

    assert person == contacts[0]


def test_add_contact():
    contacts = []

    person = add_contact(
        "Funmi",
        "Oguniyi",
        "80113159730",
        contacts
    )

    assert person == {
        "name": "Funmi",
        "house": "Oguniyi",
        "phone_number": "09045850639"
    }

    assert len(contacts) == 1


def test_delete_contact():
    contacts = [
        {
            "name": "Wisdom",
            "house": "Oguniyi",
            "phone_number": "08054522430"
        }
    ]

    deleted = delete_contact("Wisdom", contacts)

    assert deleted is True
    assert contacts == []

