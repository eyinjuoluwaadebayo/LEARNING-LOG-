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

    assert library.borrow_book("Dune", "Sam") == "Sam borrowed Dune."
    assert book.available is False
    assert len(library.loans) == 1

    assert library.return_book("Dune", "Sam") == "Dune was returned."
    assert book.available is True
    assert len(library.loans) == 0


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


if __name__ == "__main__":
    test_book_methods()
    test_borrow_and_return_book()
    test_save_and_load_data()
    print("All tests passed.")
