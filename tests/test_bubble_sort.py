import unittest

import bubble_sort as bubble_sort_module
from bubble_sort import bubble_sort, bubble_sorted


class BubbleSortTests(unittest.TestCase):
    def test_version_attribute(self) -> None:
        self.assertEqual(bubble_sort_module.__version__, "0.1.0")

    def test_in_place_sorts_and_returns_none(self) -> None:
        values = [3, 1, 2]
        result = bubble_sort(values)
        self.assertIsNone(result)
        self.assertEqual(values, [1, 2, 3])

    def test_empty_list(self) -> None:
        values: list[int] = []
        bubble_sort(values)
        self.assertEqual(values, [])

    def test_already_sorted(self) -> None:
        values = [1, 2, 3]
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3])

    def test_reverse_sorted(self) -> None:
        values = [3, 2, 1]
        bubble_sort(values)
        self.assertEqual(values, [1, 2, 3])

    def test_duplicates(self) -> None:
        values = [2, 1, 2, 1]
        bubble_sort(values)
        self.assertEqual(values, [1, 1, 2, 2])

    def test_bubble_sorted_returns_new_list(self) -> None:
        original = [2, 1, 3]
        sorted_values = bubble_sorted(original)
        self.assertEqual(sorted_values, [1, 2, 3])
        self.assertEqual(original, [2, 1, 3])

    def test_reverse(self) -> None:
        values = [1, 3, 2]
        bubble_sort(values, reverse=True)
        self.assertEqual(values, [3, 2, 1])

    def test_key(self) -> None:
        values = [-2, 1, -3]
        bubble_sort(values, key=abs)
        self.assertEqual(values, [1, -2, -3])


if __name__ == "__main__":
    unittest.main()
