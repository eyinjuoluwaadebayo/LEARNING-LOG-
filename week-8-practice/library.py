import json

from models import Book, Loan, Member

DATA_FILE = "library.json"
MAX_LOANS_PER_MEMBER = 2


class Library:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.books = []
        self.members = []
        self.loans = []

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book

        return None

    def find_member(self, name):
        for member in self.members:
            if member.name.lower() == name.lower():
                return member

        return None

    def save_data(self):
        data = {
            "books": [],
            "members": [],
            "loans": []
        }

        for book in self.books:
            data["books"].append(
                {
                    "title": book.title,
                    "author": book.author
                }
            )

        for member in self.members:
            data["members"].append(
                {
                    "name": member.name
                }
            )

        for loan in self.loans:
            data["loans"].append(
                {
                    "title": loan.book.title,
                    "member_name": loan.member.name
                }
            )

        try:
            with open(self.data_file, "w") as file:
                json.dump(data, file, indent=4)

            return True

        except OSError as error:
            print(f"Could not save library data: {error}")
            return False

    
    def load_data(self):
        try:
            with open(self.data_file, "r") as file:
                data = json.load(file)

        except FileNotFoundError:
            return True

        except json.JSONDecodeError:
            print("The library data file is corrupted.")
            return False

        if not isinstance(data, dict):
            print("Invalid library data.")
            return False

        if not isinstance(data.get("books", []), list):
            print("Invalid books data.")
            return False

        if not isinstance(data.get("members", []), list):
            print("Invalid members data.")
            return False

        if not isinstance(data.get("loans", []), list):
            print("Invalid loans data.")
            return False

        self.books = []
        self.members = []
        self.loans = []

        try:
            for saved_book in data.get("books", []):
                book = Book(
                    saved_book["title"],
                    saved_book["author"]
                )

                self.books.append(book)

            for saved_member in data.get("members", []):
                member = Member(saved_member["name"])
                self.members.append(member)

            for saved_loan in data.get("loans", []):
                book = self.find_book(saved_loan["title"])
                member = self.find_member(saved_loan["member_name"])

                if book is not None and member is not None:
                    book.check_out()
                    loan = Loan(book, member)
                    self.loans.append(loan)

        except (KeyError, TypeError):
            print("Invalid library data.")
            self.books = []
            self.members = []
            self.loans = []
            return False

        return True


    def add_book(self, book):
        existing_book = self.find_book(book.title)

        if existing_book is not None:
            return False

        self.books.append(book)

        return True

    def add_member(self, member):
        existing_member = self.find_member(member.name)

        if existing_member is not None:
            return False

        self.members.append(member)

        return True

    def list_books(self):
        if len(self.books) == 0:
            print("There are no books in the library.")
            return

        for book in self.books:
            if book.available:
                status = "Available"
            else:
                status = "Borrowed"

            print(f"{book.title} by {book.author} - {status}")

    def list_available_books(self):
        found_book = False

        for book in self.books:
            if book.available:
                print(f"{book.title} by {book.author}")
                found_book = True

        if found_book is False:
            print("There are no available books.")

    def list_member_loans(self, member_name):
        member = self.find_member(member_name)

        if member is None:
            print("Member not found.")
            return

        found_loan = False

        for loan in self.loans:
            if loan.member is member:
                print(loan.book.title)
                found_loan = True

        if found_loan is False:
            print(f"{member_name} has no borrowed books.")

    def borrow_book(self, title, member_name):
        book = self.find_book(title)

        if book is None:
            return "That book is not in the library."

        member = self.find_member(member_name)

        if member is None:
            return "That member is not registered."

        if not book.available:
            return "That book is already borrowed."

        loan_count = 0

        for loan in self.loans:
            if loan.member is member:
                loan_count += 1

        if loan_count >= MAX_LOANS_PER_MEMBER:
            return "This member has reached the borrowing limit."

        book.check_out()

        loan = Loan(book, member)

        self.loans.append(loan)

        return f"{member.name} borrowed {book.title}."

    def return_book(self, title, member_name):
        book = self.find_book(title)
        member = self.find_member(member_name)

        if book is None or member is None:
            return "No matching loan was found."

        for loan in self.loans:
            if loan.book is book and loan.member is member:
                book.return_book()

                self.loans.remove(loan)

                return f"{book.title} was returned."

        return "No matching loan was found."
