from collections.abc import Callable, MutableSequence
from typing import TypeVar


T = TypeVar("T")


EXAMPLE_VALUES: tuple[int, ...] = (64, 34, 25, 12, 22, 11, 90)


def bubble_sort(
    values: MutableSequence[T],
    *,
    key: Callable[[T], object] | None = None,
    reverse: bool = False,
) -> None:
    """Sort a mutable sequence in place using Python's stable sort."""
    if isinstance(values, list):
        _sort_list_in_place(values, key=key, reverse=reverse)
        return

    _sort_sequence_in_place(values, key=key, reverse=reverse)


def _sort_list_in_place(
    values: list[T],
    *,
    key: Callable[[T], object] | None,
    reverse: bool,
) -> None:
    values.sort(key=key, reverse=reverse)


def _sort_sequence_in_place(
    values: MutableSequence[T],
    *,
    key: Callable[[T], object] | None,
    reverse: bool,
) -> None:
    sorted_values = sorted(values, key=key, reverse=reverse)
    for index, value in enumerate(sorted_values):
        values[index] = value


def main() -> None:
    numbers = list(EXAMPLE_VALUES)
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
