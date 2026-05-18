from bubble_sort import bubbleSort, bubble_sort


_DEMO_VALUES = (64, 34, 25, 12, 22, 11, 90)
__all__ = ("bubble_sort", "bubbleSort")


def main() -> None:
    values = list(_DEMO_VALUES)
    bubble_sort(values)
    print(values)


if __name__ == "__main__":
    main()
