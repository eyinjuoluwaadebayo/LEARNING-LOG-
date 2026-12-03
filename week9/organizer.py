import os
from datetime import datetime

def organize_by_type(folder_path):
    files = get_files(folder_path)

    if not os.path.isdir(folder_path):
        return

    file_types = get_file_types(files, folder_path)
    for extension in file_types:
        files_for_type = file_types[extension]

        if extension == "":
            folder_name = "no_extension"
        else:
            folder_name = extension[1:]

        destination_folder = os.path.join(
            folder_path,
            folder_name
        )

        create_folder(destination_folder)

        for file in files_for_type:
            source = os.path.join(folder_path, file)
            destination = os.path.join(
                destination_folder,
                file
            )

            move_file(source, destination)


def organize_by_date(folder_path):
    files = get_files(folder_path)

    if not os.path.isdir(folder_path):
        return

    file_dates = get_file_dates(files, folder_path)
    for file_date in file_dates:
        files_for_date = file_dates[file_date]

        folder_name = file_date.strftime(
            "%Y-%m-%d"
        )

        destination_folder = os.path.join(
            folder_path,
            folder_name
        )

        create_folder(destination_folder)

        for file in files_for_date:
            source = os.path.join(folder_path, file)
            destination = os.path.join(
                destination_folder,
                file
            )

            move_file(source, destination)


def get_file_types(files, folder_path):
    file_types = {}

    for file in files:
        file_path = os.path.join(
            folder_path,
            file
        )

        if os.path.isfile(file_path):
            extension = os.path.splitext(file)[1]

            if extension not in file_types:
                file_types[extension] = []

            file_types[extension].append(file)

    return file_types


def get_file_dates(files, folder_path):
    file_dates = {}

    for file in files:
        file_path = os.path.join(
            folder_path,
            file
        )

        if os.path.isfile(file_path):
            timestamp = os.path.getmtime(file_path)

            file_date = datetime.fromtimestamp(
                timestamp
            ).date()

            if file_date not in file_dates:
                file_dates[file_date] = []

            file_dates[file_date].append(file)

    return file_dates


def get_files(folder_path):
    try:
        files = []

        for item in os.listdir(folder_path):
            item_path = os.path.join(
                folder_path,
                item
            )

            if os.path.isfile(item_path):
                files.append(item)

        return files

    except FileNotFoundError:
        print("Folder not found.")
        return []

    except PermissionError:
        print("Permission denied.")
        return []


def create_folder(folder_path):
    try:
        os.makedirs(
            folder_path,
            exist_ok=True
        )

    except PermissionError:
        print(
            f"Permission denied: {folder_path}"
        )


def move_file(source, destination):
    try:
        if os.path.exists(destination):
            print(f"File already exists: {destination}")
            return False

        os.rename(source, destination)
        return True

    except FileNotFoundError:
        print(f"File not found: {source}")
        return False

    except PermissionError:
        print(f"Permission denied: {source}")
        return False