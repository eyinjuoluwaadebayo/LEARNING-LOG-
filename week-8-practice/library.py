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
    def __init__(self):
        # This list will hold book objects.
        self.books = []
        # This list will hold member objects.
        self.members = []
        # This list will hold active loan objects.
        self.loans = []

    # Define a method for adding a book to the library.
    def add_book(self, book):
        # Put the given book object into the books list.
        self.books.append(book)

    # Define a method for adding a member to the library.
    def add_member(self, member):
        # Put the given member object into the members list.
        self.members.append(member)

    # Define a method for lending a book to a member by their names.
    def borrow_book(self, title, member_name):
        # Check each book stored in the library.
        for book in self.books:
            # Continue only if the title matches and the book is available.
            if book.title == title and book.available:
                # Check each member stored in the library.
                for member in self.members:
                    # Continue only if this member's name matches.
                    if member.name == member_name:
                        # Mark the book as unavailable while it is borrowed.
                        book.available = False
                        # Create a loan and add it to the active loans list.
                        self.loans.append(Loan(book, member))
                        # Tell the user who borrowed which book.
                        print(f"{member.name} borrowed {book.title}.")
                        # Stop this method because the borrowing succeeded.
                        return

        # This runs if no available matching book and member were found.
        print("Book or member not found, or the book is already borrowed.")

    # Define a method for returning a book for a particular member.
    def return_book(self, title, member_name):
        # Check each active loan in the library.
        for loan in self.loans:
            # Find a loan with both the requested book and member.
            if loan.book.title == title and loan.member.name == member_name:
                # Mark the returned book as available again.
                loan.book.available = True
                # Remove this loan from the list of active loans.
                self.loans.remove(loan)
                # Tell the user that the book was returned.
                print(f"{title} was returned.")
                # Stop this method because the return succeeded.
                return

        # This runs if there was no active loan matching both names.
        print("No matching loan was found.")


# Define the function that runs the example program.
def main():
    # Create a new library object.
    library = Library()
    # Create a book object with a title and author.
    book = Book("The Hobbit", "J.R.R. Tolkien")
    # Create a member object with a name.
    member = Member("Sam")

    # Add the book object to the library.
    library.add_book(book)
    # Add the member object to the library.
    library.add_member(member)
    # Demonstrate the member borrowing the book.
    library.borrow_book("The Hobbit", "Sam")
    # Demonstrate the member returning the book.
    library.return_book("The Hobbit", "Sam")


# Check whether this file was run directly rather than imported by another file.
if __name__ == "__main__":
    # Run the example program when this file is started directly.
    main()
