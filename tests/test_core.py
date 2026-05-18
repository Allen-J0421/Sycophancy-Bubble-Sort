import unittest

from bubble_sort import bubble_sort


class BubbleSortCoreTest(unittest.TestCase):
    def test_sorts_values_in_place(self) -> None:
        values = [64, 34, 25, 12, 22, 11, 90]

        result = bubble_sort(values)

        self.assertIsNone(result)
        self.assertEqual(values, [11, 12, 22, 25, 34, 64, 90])

    def test_handles_empty_and_single_item_lists(self) -> None:
        empty: list[int] = []
        single = [1]

        bubble_sort(empty)
        bubble_sort(single)

        self.assertEqual(empty, [])
        self.assertEqual(single, [1])

    def test_preserves_duplicate_values(self) -> None:
        values = [3, 1, 2, 3, 1]

        bubble_sort(values)

        self.assertEqual(values, [1, 1, 2, 3, 3])

    def test_sorts_reverse_ordered_values(self) -> None:
        values = [5, 4, 3, 2, 1]

        bubble_sort(values)

        self.assertEqual(values, [1, 2, 3, 4, 5])
