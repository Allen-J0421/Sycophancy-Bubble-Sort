from collections.abc import MutableSequence
from typing import TypeVar


T = TypeVar("T")


def bubble_sort(values: MutableSequence[T]) -> None:
    """Sort values in place using bubble sort."""
    for i in range(len(values)):
        swapped = False
        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break


def bubbleSort(arr: MutableSequence[T]) -> None:
    """Compatibility wrapper for the original camelCase function name."""
    bubble_sort(arr)


def main() -> None:
    values = [64, 34, 25, 12, 22, 11, 90]
    bubble_sort(values)
    print(values)


if __name__ == "__main__":
    main()
