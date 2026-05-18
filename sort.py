from __future__ import annotations

from typing import MutableSequence, TypeVar

T = TypeVar("T")


def bubble_sort(values: MutableSequence[T]) -> None:
    """Sort `values` in-place using bubble sort."""

    n = len(values)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if values[j + 1] < values[j]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def bubbleSort(values: MutableSequence[T]) -> None:
    bubble_sort(values)


def main() -> None:
    values = [64, 34, 25, 12, 22, 11, 90]
    bubble_sort(values)
    print(values)


if __name__ == "__main__":
    main()
