from collections.abc import MutableSequence

from ._types import Sortable


__all__ = ("bubble_sort", "bubbleSort")


def bubble_sort(values: MutableSequence[Sortable]) -> None:
    """Sort values in place using bubble sort."""
    pass_end = len(values) - 1

    while pass_end > 0:
        last_swap_index = 0
        for current in range(pass_end):
            next_index = current + 1
            if values[current] > values[next_index]:
                values[current], values[next_index] = (
                    values[next_index],
                    values[current],
                )
                last_swap_index = current

        pass_end = last_swap_index


def bubbleSort(values: MutableSequence[Sortable]) -> None:
    """Compatibility wrapper for the original camelCase function name."""
    bubble_sort(values)
