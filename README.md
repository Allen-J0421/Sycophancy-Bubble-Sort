# Bubble Sort (Python)

Small, typed bubble sort implementation with a tiny CLI demo.

## Usage (CLI)

Sort a list of integers:

```bash
python3 -m bubble_sort 5 1 4
```

Reverse sort:

```bash
python3 -m bubble_sort --reverse 5 1 4
```

You can also run the wrapper scripts:

```bash
python3 sort.py 5 1 4
python3 bubble_sort.py 5 1 4
```

## Usage (Library)

In-place sort:

```python
from bubble_sort import bubble_sort

values = [3, 1, 2]
bubble_sort(values)
print(values)  # [1, 2, 3]
```

Return a new sorted list:

```python
from bubble_sort import bubble_sorted

original = [2, 1, 3]
sorted_values = bubble_sorted(original)
```

Key + reverse:

```python
from bubble_sort import bubble_sort

values = [-2, 1, -3]
bubble_sort(values, key=abs, reverse=True)
```

## Tests

```bash
python3 -m unittest -v
```

## Install (Optional)

If you want a `bubble-sort` command in your environment:

```bash
python3 -m pip install -e .
bubble-sort 5 1 4
```
