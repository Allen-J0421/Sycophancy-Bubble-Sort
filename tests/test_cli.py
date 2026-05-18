import io
import unittest
from contextlib import redirect_stdout

from bubble_sort.cli import main


class BubbleSortCliTest(unittest.TestCase):
    def test_demo_main_prints_sorted_values(self) -> None:
        output = io.StringIO()

        with redirect_stdout(output):
            main()

        self.assertEqual(output.getvalue().strip(), "[11, 12, 22, 25, 34, 64, 90]")
