from collections.abc import MutableSequence

from ._types import Sortable


__all__ = ("bubble_sort", "bubbleSort")


def _swap_if_out_of_order(
    values: MutableSequence[Sortable],
    left_index: int,
) -> bool:
    right_index = left_index + 1
    if values[left_index] > values[right_index]:
        values[left_index], values[right_index] = (
            values[right_index],
            values[left_index],
        )
        return True

    return False


def bubble_sort(values: MutableSequence[Sortable]) -> None:
    """Sort values in place using bubble sort."""
    pass_end = len(values) - 1

    while pass_end > 0:
        last_swap_index = 0
        for current in range(pass_end):
            if _swap_if_out_of_order(values, current):
                last_swap_index = current

        pass_end = last_swap_index


def bubbleSort(values: MutableSequence[Sortable]) -> None:
    """Compatibility wrapper for the original camelCase function name."""
    bubble_sort(values)
