# Import JSON tools so the library can save and load its information.
import json


# Store the library data in this file.
DATA_FILE = "library.json"

# Set the maximum number of books one member can borrow at a time.
MAX_LOANS_PER_MEMBER = 2


# Define a class that describes a book.
class Book:
    # Set up a new book using its title and author.
    def __init__(self, title, author):
        # Save the title on this book object.
        self.title = title
        # Save the author's name on this book object.
        self.author = author
        # A new book is available to borrow.
        self.available = True


# Define a class that describes a library member.
class Member:
    # Set up a new member using their name.
    def __init__(self, name):
        # Save the member's name on this member object.
        self.name = name


# Define a class that connects one book to one member who borrowed it.
class Loan:
    # Set up a loan using the book and member objects.
    def __init__(self, book, member):
        # Save which book is part of this loan.
        self.book = book
        # Save which member borrowed the book.
        self.member = member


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
            with open(self.data_file, "w", encoding="utf-8") as file:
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
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)
        # A missing file means this is a new library.
        except FileNotFoundError:
            return True
        # Report bytes that are not valid text.
        except UnicodeDecodeError:
            print("The library data file is not valid text.")
            return False
        # Report invalid JSON without replacing the file.
        except json.JSONDecodeError:
            print("The library data file is corrupted.")
            return False
        # Report other file errors.
        except OSError as error:
            print(f"Could not read library data: {error}")
            return False

        # The saved data must be a dictionary with three lists.
        if (
            not isinstance(data, dict)
            or not isinstance(data.get("books"), list)
            or not isinstance(data.get("members"), list)
            or not isinstance(data.get("loans"), list)
        ):
            print("The library data file has an invalid format.")
            return False

        # Build new lists first so bad data does not partly replace this library.
        books = []
        members = []
        loans = []

        # Re-create each book object from its saved title and author.
        for saved_book in data["books"]:
            if (
                not isinstance(saved_book, dict)
                or not isinstance(saved_book.get("title"), str)
                or not isinstance(saved_book.get("author"), str)
            ):
                print("The library data file has an invalid book.")
                return False
            books.append(Book(saved_book["title"], saved_book["author"]))

        # Re-create each member object from its saved name.
        for saved_member in data["members"]:
            if (
                not isinstance(saved_member, dict)
                or not isinstance(saved_member.get("name"), str)
            ):
                print("The library data file has an invalid member.")
                return False
            members.append(Member(saved_member["name"]))

        # Re-create loans by finding the matching book and member objects.
        for saved_loan in data["loans"]:
            if (
                not isinstance(saved_loan, dict)
                or not isinstance(saved_loan.get("title"), str)
                or not isinstance(saved_loan.get("member_name"), str)
            ):
                print("The library data file has an invalid loan.")
                return False

            loan_book = None
            for book in books:
                if book.title.lower() == saved_loan["title"].lower():
                    loan_book = book
                    break

            loan_member = None
            for member in members:
                if member.name.lower() == saved_loan["member_name"].lower():
                    loan_member = member
                    break

            if loan_book is None or loan_member is None or not loan_book.available:
                print("The library data file has a loan with missing information.")
                return False

            loan_book.available = False
            loans.append(Loan(loan_book, loan_member))

        # Replace the empty lists with the completely loaded library data.
        self.books = books
        self.members = members
        self.loans = loans
        return True

    # Define a method for adding a book to the library.
    def add_book(self, book):
        # Check whether a book with this title is already in the library.
        for existing_book in self.books:
            # Compare titles without treating uppercase and lowercase as different.
            if existing_book.title.lower() == book.title.lower():
                # Tell the caller that a book with this title already exists.
                return False

        # Put the given book object into the books list.
        self.books.append(book)
        # Tell the caller that the book was added.
        return True

    # Define a method for adding a member to the library.
    def add_member(self, member):
        # Check whether a member with this name is already registered.
        for existing_member in self.members:
            # Compare names without treating uppercase and lowercase as different.
            if existing_member.name.lower() == member.name.lower():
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

        # Check each active loan in the library.
        for loan in self.loans:
            # Display the book if the loan belongs to the requested member.
            if loan.member.name.lower() == member_name.lower():
                print(loan.book.title)
                found_loan = True

        # Tell the user if the member has no active loans.
        if not found_loan:
            print(f"{member_name} has no borrowed books.")

    # Define a method for lending a book to a member by their names.
    def borrow_book(self, title, member_name):
        # Check whether the requested book is in the library.
        book_found = False
        # Check each book stored in the library.
        for book in self.books:
            # Remember that the requested title exists.
            if book.title.lower() == title.lower():
                book_found = True

        # Stop and explain if the title is not in the library.
        if not book_found:
            print("That book is not in the library.")
            return False

        # Check whether the requested member is registered.
        member_found = False
        # Check each member stored in the library.
        for member in self.members:
            # Remember that the requested member exists.
            if member.name.lower() == member_name.lower():
                member_found = True

        # Stop and explain if the member is not registered.
        if not member_found:
            print("That member is not registered.")
            return False

        # Look for a matching copy that can be borrowed.
        for book in self.books:
            # Continue only if the title matches and the book is available.
            if book.title.lower() == title.lower() and book.available:
                # Find the registered member who will borrow the book.
                for member in self.members:
                    # Continue only if this member's name matches.
                    if member.name.lower() == member_name.lower():
                        # Start counting this member's active loans.
                        member_loan_count = 0
                        # Check each active loan in the library.
                        for loan in self.loans:
                            # Count loans that belong to this member.
                            if loan.member.name.lower() == member_name.lower():
                                member_loan_count = member_loan_count + 1

                        # Stop if the member has reached the borrowing limit.
                        if member_loan_count >= MAX_LOANS_PER_MEMBER:
                            print("This member has reached the borrowing limit.")
                            return False

                        # Mark the book as unavailable while it is borrowed.
                        book.available = False
                        # Create a loan and add it to the active loans list.
                        self.loans.append(Loan(book, member))
                        # Tell the user who borrowed which book.
                        print(f"{member.name} borrowed {book.title}.")
                        # Stop this method because the borrowing succeeded.
                        return True

        # If we reached this point, all copies with this title are borrowed.
        print("That book is already borrowed.")
        return False

    # Define a method for returning a book for a particular member.
    def return_book(self, title, member_name):
        # Check each active loan in the library.
        for loan in self.loans:
            # Find a loan with both the requested book and member.
            if (
                loan.book.title.lower() == title.lower()
                and loan.member.name.lower() == member_name.lower()
            ):
                # Mark the returned book as available again.
                loan.book.available = True
                # Remove this loan from the list of active loans.
                self.loans.remove(loan)
                # Tell the user that the book was returned.
                print(f"{title} was returned.")
                # Stop this method because the return succeeded.
                return True

        # This runs if there was no active loan matching both names.
        print("No matching loan was found.")
        return False


# Define the function that runs the example program.
def main():
    # Create a new library object.
    library = Library()
    # Load saved information before showing the menu.
    if not library.load_data():
        return

    # Keep showing the menu until the user chooses to exit.
    while True:
        # Display the actions the user can choose.
        print("\nLibrary Menu")
        print("1. List books")
        print("2. Add a book")
        print("3. Add a member")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. List available books")
        print("7. Show a member's loans")
        print("8. Exit")

        # Read the user's menu choice.
        choice = input("Choose an option: ").strip()

        # Show all books and whether they are available.
        if choice == "1":
            library.list_books()
        # Ask for book details and add a new book.
        elif choice == "2":
            title = input("Book title: ").strip()
            author = input("Book author: ").strip()
            if library.add_book(Book(title, author)):
                print("Book added.")
                library.save_data()
            else:
                print("A book with that title is already in the library.")
        # Ask for a member's name and add them to the library.
        elif choice == "3":
            name = input("Member name: ").strip()
            if library.add_member(Member(name)):
                print("Member added.")
                library.save_data()
            else:
                print("A member with that name is already registered.")
        # Ask who is borrowing which book.
        elif choice == "4":
            title = input("Book title: ").strip()
            member_name = input("Member name: ").strip()
            if library.borrow_book(title, member_name):
                library.save_data()
        # Ask who is returning which book.
        elif choice == "5":
            title = input("Book title: ").strip()
            member_name = input("Member name: ").strip()
            if library.return_book(title, member_name):
                library.save_data()
        # Show books that can currently be borrowed.
        elif choice == "6":
            library.list_available_books()
        # Ask for a member and display their active loans.
        elif choice == "7":
            member_name = input("Member name: ").strip()
            library.list_member_loans(member_name)
        # Exit the menu and finish the program.
        elif choice == "8":
            print("Goodbye.")
            break
        # Handle a menu choice that is not listed.
        else:
            print("Please choose a number from 1 to 8.")


# Check whether this file was run directly rather than imported by another file.
if __name__ == "__main__":
    # Run the example program when this file is started directly.
    main()
