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

    # Mark the book as borrowed if it is available.
    def check_out(self):
        if not self.available:
            return False
        self.available = False
        return True

    # Mark the book as available if it was borrowed.
    def return_book(self):
        if self.available:
            return False
        self.available = True
        return True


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
