from collections.abc import MutableSequence
from typing import Any, Protocol, TypeVar


class SupportsGreaterThan(Protocol):
    def __gt__(self, other: Any) -> bool:
        ...


Sortable = TypeVar("Sortable", bound=SupportsGreaterThan)
SortableSequence = MutableSequence[Sortable]
