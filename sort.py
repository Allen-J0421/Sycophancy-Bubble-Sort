from collections.abc import Callable, MutableSequence
from typing import Any, TypeVar


T = TypeVar("T")


EXAMPLE_VALUES: tuple[int, ...] = (64, 34, 25, 12, 22, 11, 90)


def _decorate_values(
    values: MutableSequence[T],
    key: Callable[[T], Any] | None,
) -> list[tuple[Any, T]]:
    if key is None:
        return [(value, value) for value in values]
    return [(key(value), value) for value in values]


def _bubble_pass(values: list[tuple[Any, T]], end: int, *, reverse: bool) -> int:
    """Run one bubble-sort pass and return the last swapped index."""
    last_swap = 0
    for index in range(end):
        left_value = values[index]
        right_value = values[index + 1]
        should_swap = left_value[0] < right_value[0] if reverse else right_value[0] < left_value[0]
        if should_swap:
            values[index], values[index + 1] = right_value, left_value
            last_swap = index + 1
    return last_swap


def _write_back(values: MutableSequence[T], sorted_values: list[tuple[Any, T]]) -> None:
    for index, item in enumerate(sorted_values):
        values[index] = item[1]


def bubble_sort(
    values: MutableSequence[T],
    *,
    key: Callable[[T], Any] | None = None,
    reverse: bool = False,
) -> None:
    """Sort a mutable sequence in place using bubble sort."""
    decorated_values = _decorate_values(values, key)
    end = len(decorated_values) - 1
    while end > 0:
        end = _bubble_pass(decorated_values, end, reverse=reverse)
    _write_back(values, decorated_values)


bubbleSort = bubble_sort


def main() -> None:
    numbers = list(EXAMPLE_VALUES)
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
