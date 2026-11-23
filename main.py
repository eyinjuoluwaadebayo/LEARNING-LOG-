from organizer import organize_by_date
from organizer import organize_by_type


def main():
    folder_path = input(
        "Enter folder path: "
    ).strip()

    print("\nChoose how to organize files")
    print("1. By file type")
    print("2. By date")

    choice = input(
        "Choose an option: "
    ).strip()

    if choice == "1":
        organize_by_type(folder_path)
        print("Files organized by type.")

    elif choice == "2":
        organize_by_date(folder_path)
        print("Files organized by date.")

    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()