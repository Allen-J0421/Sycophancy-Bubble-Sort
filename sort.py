from collections.abc import Callable, MutableSequence
from dataclasses import dataclass, field
from typing import Any, TypeVar


T = TypeVar("T")


EXAMPLE_VALUES: tuple[int, ...] = (64, 34, 25, 12, 22, 11, 90)


@dataclass(order=True, slots=True)
class _DecoratedValue:
    sort_key: Any
    value: Any = field(compare=False)


def _identity(value: Any) -> Any:
    return value


def _decorate_values(
    values: MutableSequence[T],
    key: Callable[[T], Any] | None,
) -> list[_DecoratedValue]:
    sort_key = _identity if key is None else key
    return [_DecoratedValue(sort_key(value), value) for value in values]


def _bubble_pass_ascending(
    values: list[_DecoratedValue],
    end: int,
) -> int:
    """Run one bubble-sort pass and return the last swapped index."""
    last_swap = 0
    for index in range(end):
        left_value = values[index]
        right_value = values[index + 1]
        if right_value.sort_key < left_value.sort_key:
            values[index], values[index + 1] = right_value, left_value
            last_swap = index + 1
    return last_swap


def _bubble_pass_descending(values: list[_DecoratedValue], end: int) -> int:
    """Run one reverse bubble-sort pass and return the last swapped index."""
    last_swap = 0
    for index in range(end):
        left_value = values[index]
        right_value = values[index + 1]
        if left_value.sort_key < right_value.sort_key:
            values[index], values[index + 1] = right_value, left_value
            last_swap = index + 1
    return last_swap


def _write_back(values: MutableSequence[T], sorted_values: list[_DecoratedValue]) -> None:
    for index, item in enumerate(sorted_values):
        values[index] = item.value


def bubble_sort(
    values: MutableSequence[T],
    *,
    key: Callable[[T], Any] | None = None,
    reverse: bool = False,
) -> None:
    """Sort a mutable sequence in place using bubble sort."""
    decorated_values = _decorate_values(values, key)
    bubble_pass = _bubble_pass_descending if reverse else _bubble_pass_ascending
    end = len(decorated_values) - 1
    while end > 0:
        end = bubble_pass(decorated_values, end)
    _write_back(values, decorated_values)


def main() -> None:
    numbers = list(EXAMPLE_VALUES)
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
