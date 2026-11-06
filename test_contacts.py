from contacts import add_contact, delete_contact, search_for_person, load_contacts, save_contacts


def test_search_for_person_finds_contact():
    contacts = [
        {"name": "Samuel", "house": "Oguniyi", "phone_number": "08054522430"}
    ]

    result = search_for_person("samuel", contacts)

    assert result == contacts[0]


def test_search_for_person_returns_none_when_missing():
    contacts = []

    result = search_for_person("Samuel", contacts)

    assert result is None


def test_add_contact():
    contacts = []

    result = add_contact("Samuel", "Oguniyi", "08054522430", contacts)

    assert result == {
        "name": "Samuel",
        "house": "Oguniyi",
        "phone_number": "08054522430"
    }
    assert len(contacts) == 1


def test_delete_contact():
    contacts = [
        {"name": "Samuel", "house": "Oguniyi", "phone_number": "08054522430"}
    ]

    result = delete_contact("Samuel", contacts)

    assert result is True
    assert contacts == []


def test_save_and_load_contacts(tmp_path):
    file_path = tmp_path / "contacts.json"
    contacts = [
        {"name": "Samuel", "house": "Oguniyi", "phone_number": "08054522430"}
    ]

    save_contacts(contacts, file_path)
    loaded_contacts = load_contacts(file_path)

    assert loaded_contacts == contacts
