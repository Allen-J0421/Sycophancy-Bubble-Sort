from collections.abc import Callable, MutableSequence
from typing import Any, Protocol, TypeVar, overload, cast


class SupportsLessThan(Protocol):
    def __lt__(self, other: object) -> bool:
        ...


ComparableT = TypeVar("ComparableT", bound=SupportsLessThan)
T = TypeVar("T")
K = TypeVar("K", bound=SupportsLessThan)


EXAMPLE_VALUES: tuple[int, ...] = (64, 34, 25, 12, 22, 11, 90)


def _comparison_value(
    value: Any,
    key: Callable[[Any], SupportsLessThan] | None,
) -> SupportsLessThan:
    if key is None:
        return cast(SupportsLessThan, value)
    return key(value)


def _bubble_pass(
    values: MutableSequence[Any],
    end: int,
    *,
    key: Callable[[Any], SupportsLessThan] | None,
    reverse: bool,
) -> int:
    """Run one bubble-sort pass and return the last swapped index."""
    last_swap = 0
    for index in range(end):
        left_value = _comparison_value(values[index], key)
        right_value = _comparison_value(values[index + 1], key)
        should_swap = left_value < right_value if reverse else right_value < left_value
        if should_swap:
            values[index], values[index + 1] = values[index + 1], values[index]
            last_swap = index + 1
    return last_swap


@overload
def bubble_sort(
    values: MutableSequence[ComparableT],
    *,
    key: None = None,
    reverse: bool = False,
) -> None:
    ...


@overload
def bubble_sort(
    values: MutableSequence[T],
    *,
    key: Callable[[T], K],
    reverse: bool = False,
) -> None:
    ...


def bubble_sort(
    values: MutableSequence[Any],
    *,
    key: Callable[[Any], SupportsLessThan] | None = None,
    reverse: bool = False,
) -> None:
    """Sort a mutable sequence in place using bubble sort."""
    end = len(values) - 1
    while end > 0:
        end = _bubble_pass(values, end, key=key, reverse=reverse)


def bubbleSort(
    arr: MutableSequence[Any],
    *,
    key: Callable[[Any], SupportsLessThan] | None = None,
    reverse: bool = False,
) -> None:
    """Backward-compatible wrapper for the original API."""
    bubble_sort(arr, key=key, reverse=reverse)


def main() -> None:
    numbers = list(EXAMPLE_VALUES)
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
