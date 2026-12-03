import json
import os

from library import Library
from models import Book, Member

DATA_FILE = "test_library_data.json"


def test_book_methods():
    book = Book("Dune", "Frank Herbert")

    assert book.available is True

    assert book.check_out() is True
    assert book.available is False

    assert book.check_out() is False

    assert book.return_book() is True
    assert book.available is True

    assert book.return_book() is False


def test_borrow_and_return_book():
    library = Library()

    book = Book("Dune", "Frank Herbert")
    member = Member("Sam")

    library.add_book(book)
    library.add_member(member)

    result = library.borrow_book("Dune", "Sam")

    assert result == "Sam borrowed Dune."
    assert book.available is False
    assert len(library.loans) == 1

    result = library.return_book("Dune", "Sam")

    assert result == "Dune was returned."
    assert book.available is True
    assert len(library.loans) == 0


def test_duplicate_books():
    library = Library()

    assert library.add_book(
        Book("Dune", "Frank Herbert")
    ) is True

    assert library.add_book(
        Book("Dune", "Another Author")
    ) is False


def test_duplicate_members():
    library = Library()

    assert library.add_member(
        Member("Sam")
    ) is True

    assert library.add_member(
        Member("Sam")
    ) is False


def test_borrow_limit():
    library = Library()

    library.add_book(Book("Book1", "Author"))
    library.add_book(Book("Book2", "Author"))
    library.add_book(Book("Book3", "Author"))

    library.add_member(Member("Sam"))

    assert library.borrow_book(
        "Book1",
        "Sam"
    ) == "Sam borrowed Book1."

    assert library.borrow_book(
        "Book2",
        "Sam"
    ) == "Sam borrowed Book2."

    assert (
        library.borrow_book("Book3", "Sam")
        == "This member has reached the borrowing limit."
    )


def test_invalid_data_file():
    with open(DATA_FILE, "w") as file:
        json.dump([1, 2, 3], file)

    library = Library(DATA_FILE)

    assert library.load_data() is False

    os.remove(DATA_FILE)


def test_save_and_load_data():
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)

    library = Library(DATA_FILE)

    book = Book("Dune", "Frank Herbert")
    member = Member("Sam")

    library.add_book(book)
    library.add_member(member)

    library.borrow_book("Dune", "Sam")

    assert library.save_data() is True

    loaded_library = Library(DATA_FILE)

    assert loaded_library.load_data() is True
    assert loaded_library.books[0].title == "Dune"
    assert loaded_library.books[0].available is False
    assert loaded_library.members[0].name == "Sam"
    assert len(loaded_library.loans) == 1

    os.remove(DATA_FILE)


def test_find_book():
    library = Library()

    book = Book("Dune", "Frank Herbert")

    library.add_book(book)

    assert library.find_book("Dune") is book
    assert library.find_book("Unknown") is None


def test_find_member():
    library = Library()

    member = Member("Sam")

    library.add_member(member)

    assert library.find_member("Sam") is member
    assert library.find_member("Unknown") is None


def test_borrow_missing_book():
    library = Library()

    library.add_member(Member("Sam"))

    assert (
        library.borrow_book("Unknown", "Sam")
        == "That book is not in the library."
    )


def test_borrow_missing_member():
    library = Library()

    library.add_book(Book("Dune", "Frank Herbert"))

    result = library.borrow_book("Dune", "Ghost")

    assert result == "That member is not registered."

def test_load_data_with_missing_author(tmp_path):
    file = tmp_path / "bad_library.json"

    with open(file, "w") as data_file:
        json.dump(
            {
                "books": [{"title": "Dune"}],
                "members": [],
                "loans": []
            },
            data_file
        )

    library = Library(str(file))

    result = library.load_data()

    assert result is False
    assert library.books == []

def test_load_data_with_invalid_books_type(tmp_path):
    file = tmp_path / "bad_library.json"

    with open(file, "w") as data_file:
        json.dump(
            {
                "books": "abc",
                "members": [],
                "loans": []
            },
            data_file
        )

    library = Library(str(file))

    result = library.load_data()

    assert result is False
    assert library.books == []