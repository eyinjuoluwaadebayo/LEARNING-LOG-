# Import JSON tools so the library can save and load its information.
import json

from models import Book, Loan, Member


# Store the library data in this file.
DATA_FILE = "library.json"

# Set the maximum number of books one member can borrow at a time.
MAX_LOANS_PER_MEMBER = 2


# Define a class that manages books, members, and loans.
class Library:
    # Set up a new library with empty lists.
    def __init__(self, data_file=DATA_FILE):
        # Remember the file used to save this library.
        self.data_file = data_file
        # This list will hold book objects.
        self.books = []
        # This list will hold member objects.
        self.members = []
        # This list will hold active loan objects.
        self.loans = []

    # Find a book by title, ignoring capitalization.
    def find_book(self, title):
        # Check each book stored in the library.
        for book in self.books:
            # Return the matching book object.
            if book.title.lower() == title.lower():
                return book

        # Return None when no book has that title.
        return None

    # Find a member by name, ignoring capitalization.
    def find_member(self, name):
        # Check each member stored in the library.
        for member in self.members:
            # Return the matching member object.
            if member.name.lower() == name.lower():
                return member

        # Return None when no member has that name.
        return None

    # Save the books, members, and loans as JSON.
    def save_data(self):
        # Make an empty dictionary for all the library information.
        data = {"books": [], "members": [], "loans": []}

        # Add each book's title and author to the data.
        for book in self.books:
            data["books"].append({"title": book.title, "author": book.author})

        # Add each member's name to the data.
        for member in self.members:
            data["members"].append({"name": member.name})

        # Add each loan using the book title and member name.
        for loan in self.loans:
            data["loans"].append(
                {"title": loan.book.title, "member_name": loan.member.name}
            )

        # Try to write the data to the JSON file.
        try:
            with open(self.data_file, "w") as file:
                json.dump(data, file, indent=4)
        # Tell the user if the file could not be written.
        except OSError as error:
            print(f"Could not save library data: {error}")
            return False

        # Tell the caller that saving succeeded.
        return True

    # Load books, members, and loans from the JSON file.
    def load_data(self):
        # Try to open the saved library data.
        try:
            with open(self.data_file, "r") as file:
                data = json.load(file)
        # A missing file means this is a new library.
        except FileNotFoundError:
            return True
        # Report invalid JSON without replacing the file.
        except json.JSONDecodeError:
            print("The library data file is corrupted.")
            return False

        # Clear the current data before adding the saved information.
        self.books = []
        self.members = []
        self.loans = []

        # Re-create each book object from its saved title and author.
        for saved_book in data["books"]:
            self.books.append(Book(saved_book["title"], saved_book["author"]))

        # Re-create each member object from its saved name.
        for saved_member in data["members"]:
            self.members.append(Member(saved_member["name"]))

        # Re-create loans by finding the matching book and member objects.
        for saved_loan in data["loans"]:
            book = self.find_book(saved_loan["title"])
            member = self.find_member(saved_loan["member_name"])
            book.check_out()
            self.loans.append(Loan(book, member))

        return True

    # Define a method for adding a book to the library.
    def add_book(self, book):
        # Check whether a book with this title is already in the library.
        if self.find_book(book.title) is not None:
            # Tell the caller that a book with this title already exists.
            return False

        # Put the given book object into the books list.
        self.books.append(book)
        # Tell the caller that the book was added.
        return True

    # Define a method for adding a member to the library.
    def add_member(self, member):
        # Check whether a member with this name is already registered.
        if self.find_member(member.name) is not None:
            # Tell the caller that a member with this name already exists.
            return False

        # Put the given member object into the members list.
        self.members.append(member)
        # Tell the caller that the member was added.
        return True

    # Define a method that displays every book and its availability.
    def list_books(self):
        # Tell the user when the library has no books yet.
        if len(self.books) == 0:
            print("There are no books in the library.")
            return

        # Check each book stored in the library.
        for book in self.books:
            # Start by describing the book as available.
            status = "Available"
            # Change the status if someone has borrowed the book.
            if not book.available:
                status = "Borrowed"
            # Display the book's title, author, and current status.
            print(f"{book.title} by {book.author} - {status}")

    # Define a method that displays only books available to borrow.
    def list_available_books(self):
        # Track whether at least one available book was found.
        found_book = False

        # Check each book stored in the library.
        for book in self.books:
            # Display the book only if it is available.
            if book.available:
                print(f"{book.title} by {book.author}")
                found_book = True

        # Tell the user if there were no available books.
        if not found_book:
            print("There are no available books.")

    # Define a method that displays the active loans for one member.
    def list_member_loans(self, member_name):
        # Track whether this member has any active loans.
        found_loan = False
        # Find the registered member object.
        member = self.find_member(member_name)

        # Check each active loan in the library.
        for loan in self.loans:
            # Display the book if the loan belongs to the requested member.
            if member is not None and loan.member is member:
                print(loan.book.title)
                found_loan = True

        # Tell the user if the member has no active loans.
        if not found_loan:
            print(f"{member_name} has no borrowed books.")

    # Define a method for lending a book to a member by their names.
    def borrow_book(self, title, member_name):
        # Find the requested book object.
        book = self.find_book(title)
        # Stop and explain if the title is not in the library.
        if book is None:
            return "That book is not in the library."

        # Find the requested member object.
        member = self.find_member(member_name)
        # Stop and explain if the member is not registered.
        if member is None:
            return "That member is not registered."

        # Stop if this book is currently borrowed.
        if not book.available:
            return "That book is already borrowed."

        # Start counting this member's active loans.
        member_loan_count = 0
        # Check each active loan in the library.
        for loan in self.loans:
            # Count loans that belong to this member object.
            if loan.member is member:
                member_loan_count = member_loan_count + 1

        # Stop if the member has reached the borrowing limit.
        if member_loan_count >= MAX_LOANS_PER_MEMBER:
            return "This member has reached the borrowing limit."

        # Mark the book as unavailable while it is borrowed.
        book.check_out()
        # Create a loan and add it to the active loans list.
        self.loans.append(Loan(book, member))
        # Return a message describing the successful borrow.
        return f"{member.name} borrowed {book.title}."

    # Define a method for returning a book for a particular member.
    def return_book(self, title, member_name):
        # Find the book and member objects using the entered names.
        book = self.find_book(title)
        member = self.find_member(member_name)

        # Stop if either name does not match a library record.
        if book is None or member is None:
            return "No matching loan was found."

        # Check each active loan in the library.
        for loan in self.loans:
            # Find a loan connected to these exact book and member objects.
            if loan.book is book and loan.member is member:
                # Mark the returned book as available again.
                book.return_book()
                # Remove this loan from the list of active loans.
                self.loans.remove(loan)
                # Return a message using the book's saved title.
                return f"{book.title} was returned."

        # Return a message if there was no active loan matching both objects.
        return "No matching loan was found."


