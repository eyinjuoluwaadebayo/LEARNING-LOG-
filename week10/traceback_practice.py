import argparse


def divide_by_zero():
    return 10 / 0


def wrong_type():
    return "Total: " + 10


def open_missing_file():
    with open("week10_file_that_does_not_exist.txt", "r") as file:
        return file.read()


def main():
    parser = argparse.ArgumentParser(
        description="Run one example error to practice reading a traceback."
    )
    parser.add_argument(
        "example",
        choices=["zero", "type", "missing-file"],
    )
    args = parser.parse_args()

    if args.example == "zero":
        print(divide_by_zero())
    elif args.example == "type":
        print(wrong_type())
    else:
        print(open_missing_file())


if __name__ == "__main__":
    main()
