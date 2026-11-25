import os

from file_organizer.week9.organizer import (
    get_files,
    get_file_types,
    get_file_dates,
    create_folder,
    move_file
)


def test_get_files():
    os.mkdir("test_folder")

    with open("test_folder/file1.txt", "w") as file:
        file.write("hello")

    files = get_files("test_folder")

    assert "file1.txt" in files

    os.remove("test_folder/file1.txt")
    os.rmdir("test_folder")


def test_get_file_types():
    os.mkdir("test_folder")

    with open("test_folder/file1.txt", "w") as file:
        file.write("hello")

    with open("test_folder/file2.pdf", "w") as file:
        file.write("hello")

    files = get_files("test_folder")
    file_types = get_file_types(files, "test_folder")

    assert ".txt" in file_types
    assert ".pdf" in file_types

    os.remove("test_folder/file1.txt")
    os.remove("test_folder/file2.pdf")
    os.rmdir("test_folder")


def test_create_folder():
    create_folder("new_folder")

    assert os.path.exists("new_folder")

    os.rmdir("new_folder")


def test_move_file():
    with open("source.txt", "w") as file:
        file.write("hello")

    move_file("source.txt", "destination.txt")

    assert os.path.exists("destination.txt")

    os.remove("destination.txt")


def test_get_file_dates():
    os.mkdir("test_folder")

    with open("test_folder/file1.txt", "w") as file:
        file.write("hello")

    files = get_files("test_folder")
    file_dates = get_file_dates(files, "test_folder")

    assert len(file_dates) == 1

    os.remove("test_folder/file1.txt")
    os.rmdir("test_folder")


def test_missing_folder():
    files = get_files("folder_that_does_not_exist")

    assert files == []


def test_empty_folder():
    os.mkdir("empty_folder")

    files = get_files("empty_folder")

    assert files == []

    os.rmdir("empty_folder")


if __name__ == "__main__":
    test_get_files()
    test_get_file_types()
    test_create_folder()
    test_move_file()
    test_get_file_dates()
    test_missing_folder()
    test_empty_folder()

    print("All tests passed.")
