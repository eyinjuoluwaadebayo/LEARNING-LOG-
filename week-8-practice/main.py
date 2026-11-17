from library import Library
from models import Book, Member


# Run the interactive library program.
def main(data_file="library.json"):
    # Create a library that uses the selected data file.
    library = Library(data_file)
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
            if title == "" or author == "":
                print("Book title and author cannot be empty.")
            elif library.add_book(Book(title, author)):
                print("Book added.")
                library.save_data()
            else:
                print("A book with that title is already in the library.")
        # Ask for a member's name and add them to the library.
        elif choice == "3":
            name = input("Member name: ").strip()
            if name == "":
                print("Member name cannot be empty.")
            elif library.add_member(Member(name)):
                print("Member added.")
                library.save_data()
            else:
                print("A member with that name is already registered.")
        # Ask who is borrowing which book.
        elif choice == "4":
            title = input("Book title: ").strip()
            member_name = input("Member name: ").strip()
            previous_loan_count = len(library.loans)
            message = library.borrow_book(title, member_name)
            print(message)
            if len(library.loans) > previous_loan_count:
                library.save_data()
        # Ask who is returning which book.
        elif choice == "5":
            title = input("Book title: ").strip()
            member_name = input("Member name: ").strip()
            previous_loan_count = len(library.loans)
            message = library.return_book(title, member_name)
            print(message)
            if len(library.loans) < previous_loan_count:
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


# Run the program only when main.py is started directly.
if __name__ == "__main__":
    main()
