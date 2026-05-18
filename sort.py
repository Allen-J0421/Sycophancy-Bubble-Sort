from typing import List


EXAMPLE_VALUES = [64, 34, 25, 12, 22, 11, 90]


def _bubble_pass(values: List[int], end: int) -> bool:
    """Run one bubble-sort pass and report whether any swaps occurred."""
    swapped = False
    for index in range(end):
        if values[index] > values[index + 1]:
            values[index], values[index + 1] = values[index + 1], values[index]
            swapped = True
    return swapped


def bubble_sort(values: List[int]) -> None:
    """Sort a list of integers in place using bubble sort."""
    for end in range(len(values) - 1, 0, -1):
        if not _bubble_pass(values, end):
            break


def bubbleSort(arr: List[int]) -> None:
    """Backward-compatible wrapper for the original API."""
    bubble_sort(arr)


def main() -> None:
    numbers = EXAMPLE_VALUES.copy()
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
