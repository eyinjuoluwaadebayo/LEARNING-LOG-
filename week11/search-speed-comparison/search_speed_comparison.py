def linear_search(items, target):
    for index in range(len(items)):
        if items[index] == target:
            return index

    return -1


def binary_search(items, target):
    left = 0
    right = len(items) - 1

    while left <= right:
        middle = (left + right) // 2

        if items[middle] == target:
            return middle

        elif items[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1

import time


def measure_time(
    search_function,
    numbers,
    target,
    repetitions
):
    start_time = time.perf_counter()

    for i in range(repetitions):
        search_function(
            numbers,
            target
        )

    end_time = time.perf_counter()

    average_time = (
        end_time - start_time
    ) / repetitions

    return average_time


def compare_search_speeds():
    sizes = [
        1000,
        100000,
        1000000
    ]

    for size in sizes:
        numbers = list(
            range(size)
        )

        target = size - 1

        if size == 1000:
            repetitions = 1000

        elif size == 100000:
            repetitions = 100

        else:
            repetitions = 10

        linear_time = measure_time(
            linear_search,
            numbers,
            target,
            repetitions
        )

        binary_time = measure_time(
            binary_search,
            numbers,
            target,
            repetitions
        )

        print()
        print(
            f"Number of items: {size}"
        )

        print(
            f"Linear Search: "
            f"{linear_time:.8f} seconds"
        )

        print(
            f"Binary Search: "
            f"{binary_time:.8f} seconds"
        )


def main():
    compare_search_speeds()


if __name__ == "__main__":
    main()