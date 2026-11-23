from school import login, signup


def main():
    while True:
        print("\n1. --- LOGIN ---")
        print("2. --- SIGN UP ---")
        print("3. --- EXIT ---")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            login()
        elif choice == 2:
            signup()
        elif choice == 3:
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
