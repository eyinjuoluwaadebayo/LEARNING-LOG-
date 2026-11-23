class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def check_out(self):
        if not self.available:
            return False

        self.available = False
        return True

    def return_book(self):
        if self.available:
            return False

        self.available = True
        return True


class Member:
    def __init__(self, name):
        self.name = name


class Loan:
    def __init__(self, book, member):
        self.book = book
        self.member = member
