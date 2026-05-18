from __future__ import annotations

from typing import MutableSequence, Sequence, TypeVar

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


def bubble_sorted(values: Sequence[T]) -> list[T]:
    """Return a new list containing `values` in ascending order."""

    result = list(values)
    bubble_sort(result)
    return result


def bubbleSort(values: MutableSequence[T]) -> None:
    bubble_sort(values)

