from unittest.mock import patch

from library import Library
from models import Book, Member


def test_menu_rejects_empty_book_and_member_information(capsys, tmp_path):
    # Choose add book with a blank title, then add member with a blank name.
    answers = ["2", "", "An Author", "3", "   ", "8"]
    with patch("builtins.input", side_effect=answers):
        from main import main

        main(tmp_path / "library.json")

    output = capsys.readouterr().out
    assert "Book title and author cannot be empty." in output
    assert "Member name cannot be empty." in output
    assert "Book added." not in output
    assert "Member added." not in output


def test_borrowing_creates_loan_and_marks_book_borrowed():
    # Make a library and put one book and member in it.
    library = Library()
    book = Book("Dune", "Frank Herbert")
    member = Member("Sam")
    library.add_book(book)
    library.add_member(member)

    # Borrow the book and check that the library recorded the loan.
    message = library.borrow_book("Dune", "Sam")
    assert message == "Sam borrowed Dune."
    assert book.available is False
    assert len(library.loans) == 1
    assert library.loans[0].book == book
    assert library.loans[0].member == member


def test_returning_book_removes_loan_and_makes_book_available():
    # Set up a library with a book that Sam has borrowed.
    library = Library()
    book = Book("Dune", "Frank Herbert")
    member = Member("Sam")
    library.add_book(book)
    library.add_member(member)
    library.borrow_book("Dune", "Sam")

    # Return the book and check that the loan is gone.
    message = library.return_book("Dune", "Sam")
    assert message == "Dune was returned."
    assert book.available is True
    assert len(library.loans) == 0


def test_library_rejects_duplicate_book_titles_and_member_names():
    # Create one book and one member.
    library = Library()
    assert library.add_book(Book("Dune", "Frank Herbert")) is True
    assert library.add_member(Member("Sam")) is True

    # Uppercase and lowercase versions count as the same title or name.
    assert library.add_book(Book("dune", "Another Author")) is False
    assert library.add_member(Member("sam")) is False
    assert len(library.books) == 1
    assert len(library.members) == 1


def test_find_methods_return_matching_objects_or_none():
    # Add one book and member so the library can search for them.
    library = Library()
    book = Book("Dune", "Frank Herbert")
    member = Member("Sam")
    library.add_book(book)
    library.add_member(member)

    # Lookups ignore capitalization and return the original objects.
    assert library.find_book("dune") is book
    assert library.find_member("SAM") is member

    # Lookups return None when no matching object exists.
    assert library.find_book("Missing") is None
    assert library.find_member("Alex") is None


def test_book_and_member_lookups_ignore_capitalization(capsys):
    # Store a book and member using their usual capitalization.
    library = Library()
    book = Book("Dune", "Frank Herbert")
    library.add_book(book)
    library.add_member(Member("Sam"))

    # Use different capitalization to borrow, view, and return the book.
    assert library.borrow_book("dune", "sam") == "Sam borrowed Dune."
    library.list_member_loans("SAM")
    assert "Dune" in capsys.readouterr().out
    assert library.return_book("DUNE", "SAM") == "Dune was returned."

    # Check that the book is available again after the return.
    assert book.available is True
    assert len(library.loans) == 0


def test_borrowing_reports_different_errors(capsys):
    # Set up a library with one book and one member.
    library = Library()
    library.add_book(Book("Dune", "Frank Herbert"))
    library.add_member(Member("Sam"))

    # A missing book should have its own message.
    assert library.borrow_book("Missing Book", "Sam") == "That book is not in the library."

    # An unregistered member should have a different message.
    assert library.borrow_book("Dune", "Alex") == "That member is not registered."

    # A second attempt to borrow the same book should say it is already borrowed.
    library.borrow_book("Dune", "Sam")
    assert library.borrow_book("Dune", "Sam") == "That book is already borrowed."


def test_member_cannot_borrow_more_than_two_books(capsys):
    # Create three books and register two members.
    library = Library()
    library.add_book(Book("Book One", "Author"))
    library.add_book(Book("Book Two", "Author"))
    library.add_book(Book("Book Three", "Author"))
    library.add_member(Member("Sam"))
    library.add_member(Member("Alex"))

    # Sam borrows two books, then the third request is rejected.
    library.borrow_book("Book One", "Sam")
    library.borrow_book("Book Two", "Sam")
    message = library.borrow_book("Book Three", "Sam")
    assert message == "This member has reached the borrowing limit."
    assert len(library.loans) == 2

    # The limit belongs to Sam, so Alex can still borrow the third book.
    library.borrow_book("Book Three", "Alex")
    assert len(library.loans) == 3


def test_library_saves_and_loads_books_members_and_loans(tmp_path):
    # Use a temporary JSON file so the test does not affect real library data.
    data_file = tmp_path / "library.json"
    library = Library(data_file)
    book = Book("Dune", "Frank Herbert")
    member = Member("Sam")
    library.add_book(book)
    library.add_member(member)
    library.borrow_book("Dune", "Sam")

    # Save the library, then load it into a new Library object.
    assert library.save_data() is True
    loaded_library = Library(data_file)
    assert loaded_library.load_data() is True

    # Check that the book, member, and active loan were restored.
    assert len(loaded_library.books) == 1
    assert loaded_library.books[0].title == "Dune"
    assert loaded_library.books[0].available is False
    assert len(loaded_library.members) == 1
    assert loaded_library.members[0].name == "Sam"
    assert len(loaded_library.loans) == 1
    assert loaded_library.loans[0].book == loaded_library.books[0]
    assert loaded_library.loans[0].member == loaded_library.members[0]


def test_corrupted_library_file_is_reported_without_replacing_data(tmp_path, capsys):
    # Create a file that is not valid JSON.
    data_file = tmp_path / "library.json"
    data_file.write_text("{broken", encoding="utf-8")
    library = Library(data_file)

    # Loading should fail and leave the broken file unchanged.
    assert library.load_data() is False
    assert data_file.read_text(encoding="utf-8") == "{broken"
    assert "corrupted" in capsys.readouterr().out


def test_save_error_keeps_previous_library_file(tmp_path, monkeypatch, capsys):
    # Create an existing file that should not be lost if saving fails.
    data_file = tmp_path / "library.json"
    data_file.write_text("previous data", encoding="utf-8")
    library = Library(data_file)
    library.add_book(Book("Dune", "Frank Herbert"))

    # Make the JSON write fail before the temporary file can replace the old one.
    def fail_to_write(data, file, indent):
        raise OSError("simulated write error")

    monkeypatch.setattr("library.json.dump", fail_to_write)

    # Saving should report failure and leave the old file's contents intact.
    assert library.save_data() is False
    assert data_file.read_text(encoding="utf-8") == "previous data"
    assert "Could not save library data" in capsys.readouterr().out
