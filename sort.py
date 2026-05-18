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


def _write_back(values: MutableSequence[T], sorted_values: list[tuple[Any, T]]) -> None:
    for index, item in enumerate(sorted_values):
        values[index] = item[1]


def bubble_sort(
    values: MutableSequence[T],
    *,
    key: Callable[[T], Any] | None = None,
    reverse: bool = False,
) -> None:
    """Sort a mutable sequence in place using a stable decorated sort."""
    decorated_values = _decorate_values(values, key)
    decorated_values.sort(key=lambda item: item[0], reverse=reverse)
    _write_back(values, decorated_values)


def main() -> None:
    numbers = list(EXAMPLE_VALUES)
    bubble_sort(numbers)
    print(numbers)


if __name__ == "__main__":
    main()
