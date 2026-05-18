import io
import unittest
from contextlib import redirect_stdout

from bubble_sort.cli import main
from bubble_sort.defaults import DEMO_VALUES


class BubbleSortCliTest(unittest.TestCase):
    def test_demo_main_prints_sorted_values(self) -> None:
        output = io.StringIO()
        expected = str(sorted(DEMO_VALUES))

        with redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue().strip(), expected)
