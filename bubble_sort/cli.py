import sys
from collections.abc import Iterable
from typing import Optional, TextIO

from ._algorithm import bubble_sort
from .defaults import DEMO_VALUES


def _sorted_values(values: Iterable[int]) -> list[int]:
    sorted_values = list(values)
    bubble_sort(sorted_values)
    return sorted_values


def main(
    values: Iterable[int] = DEMO_VALUES,
    stream: Optional[TextIO] = None,
) -> None:
    output = sys.stdout if stream is None else stream
    print(_sorted_values(values), file=output)
