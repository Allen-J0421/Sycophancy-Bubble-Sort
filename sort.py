from typing import List


def bubble_sort(values: List[int]) -> None:
    """Sort a list of integers in place using bubble sort."""
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True
        if not swapped:
            break


def bubbleSort(arr: List[int]) -> None:
    """Backward-compatible wrapper for the original API."""
    bubble_sort(arr)


def main() -> None:
    numbers = [64, 34, 25, 12, 22, 11, 90]
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
