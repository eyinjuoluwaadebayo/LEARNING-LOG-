from library import Library
from models import Book, Member


def main(data_file="library.json"):
    library = Library(data_file)

    if not library.load_data():
        return

    while True:
        print("\nLibrary Menu")
        print("1. List books")
        print("2. Add a book")
        print("3. Add a member")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. List available books")
        print("7. Show a member's loans")
        print("8. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            library.list_books()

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

        elif choice == "3":
            name = input("Member name: ").strip()

            if name == "":
                print("Member name cannot be empty.")

            elif library.add_member(Member(name)):
                print("Member added.")
                library.save_data()

            else:
                print("A member with that name is already registered.")

        elif choice == "4":
            title = input("Book title: ").strip()
            member_name = input("Member name: ").strip()

            loan_count_before = len(library.loans)

            message = library.borrow_book(title, member_name)

            print(message)

            if len(library.loans) > loan_count_before:
                library.save_data()

        elif choice == "5":
            title = input("Book title: ").strip()
            member_name = input("Member name: ").strip()

            loan_count_before = len(library.loans)

            message = library.return_book(title, member_name)

            print(message)

            if len(library.loans) < loan_count_before:
                library.save_data()

        elif choice == "6":
            library.list_available_books()

        elif choice == "7":
            member_name = input("Member name: ").strip()

            library.list_member_loans(member_name)

        elif choice == "8":
            print("Goodbye.")
            break

        else:
            print("Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()
