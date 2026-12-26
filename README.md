# rafty

Clock page CLK2612260730A, published 2026-12-26 07:30 UTC.

A steeper roof sheds snow sooner but quietly asks for longer timber.

Here the sloped length of a roof rafter is worked out by `rafty.py`, plain Python 3 from top to bottom.

## The whole file

`rafty.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""rafty: sloped length of a roof rafter."""
import sys
from math import cos, radians


def calc(half_span_m, pitch_deg, overhang_m):
    """rafty takes half_span_m, pitch_deg, overhang_m."""
    return round(half_span_m/cos(radians(pitch_deg))+overhang_m, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: rafty.py half_span_m pitch_deg overhang_m")
    rafty_in = [float(x) for x in sys.argv[1:]]
    print(calc(*rafty_in), "metres of rafter")
```
## Running

A first go with `rafty`:

```sh
python3 rafty.py 3 30 0.3
```

What `rafty` writes back:

```
3.76 metres of rafter
```

`rafty` expects half_span_m, pitch_deg, overhang_m and nothing more.

## Table

Each cell of the last column was computed by `rafty`, holding overhang_m at 0.3.

| half_span_m | pitch_deg | rafty says |
|---|---|---|
| 1.5 | 15 | 1.85 metres of rafter |
| 1.5 | 22.5 | 1.92 metres of rafter |
| 1.5 | 30 | 2.03 metres of rafter |
| 1.5 | 40 | 2.26 metres of rafter |
| 1.5 | 45 | 2.42 metres of rafter |
| 2 | 15 | 2.37 metres of rafter |
| 2 | 22.5 | 2.46 metres of rafter |
| 2 | 30 | 2.61 metres of rafter |
| 2 | 40 | 2.91 metres of rafter |
| 2 | 45 | 3.13 metres of rafter |
| 3 | 15 | 3.41 metres of rafter |
| 3 | 22.5 | 3.55 metres of rafter |
| 3 | 30 | 3.76 metres of rafter |
| 3 | 40 | 4.22 metres of rafter |
| 3 | 45 | 4.54 metres of rafter |
| 4 | 15 | 4.44 metres of rafter |
| 4 | 22.5 | 4.63 metres of rafter |
| 4 | 30 | 4.92 metres of rafter |
| 4 | 40 | 5.52 metres of rafter |
| 4 | 45 | 5.96 metres of rafter |
| 5 | 15 | 5.48 metres of rafter |
| 5 | 22.5 | 5.71 metres of rafter |
| 5 | 30 | 6.07 metres of rafter |
| 5 | 40 | 6.83 metres of rafter |
| 5 | 45 | 7.37 metres of rafter |

## Errors

Range checking is left to you: `rafty` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

## Assumptions

The overhang is measured along the slope. Ridge board thickness and birdsmouth cuts are left to the carpenter.

## Sample calls

Calls to `rafty` with the replies underneath each.

```console
$ python3 rafty.py 1.5 15 0.3
1.85 metres of rafter
$ python3 rafty.py 1.5 22.5 0.3
1.92 metres of rafter
$ python3 rafty.py 1.5 30 0.3
2.03 metres of rafter
$ python3 rafty.py 1.5 40 0.3
2.26 metres of rafter
$ python3 rafty.py 1.5 45 0.3
2.42 metres of rafter
$ python3 rafty.py 2 15 0.3
2.37 metres of rafter
$ python3 rafty.py 2 22.5 0.3
2.46 metres of rafter
$ python3 rafty.py 2 30 0.3
2.61 metres of rafter
$ python3 rafty.py 2 40 0.3
2.91 metres of rafter
$ python3 rafty.py 2 45 0.3
3.13 metres of rafter
$ python3 rafty.py 3 15 0.3
3.41 metres of rafter
$ python3 rafty.py 3 22.5 0.3
3.55 metres of rafter
$ python3 rafty.py 3 30 0.3
3.76 metres of rafter
$ python3 rafty.py 3 40 0.3
4.22 metres of rafter
$ python3 rafty.py 3 45 0.3
4.54 metres of rafter
$ python3 rafty.py 4 15 0.3
4.44 metres of rafter
$ python3 rafty.py 4 22.5 0.3
4.63 metres of rafter
$ python3 rafty.py 4 30 0.3
4.92 metres of rafter
$ python3 rafty.py 4 40 0.3
5.52 metres of rafter
$ python3 rafty.py 4 45 0.3
5.96 metres of rafter
$ python3 rafty.py 5 15 0.3
5.48 metres of rafter
$ python3 rafty.py 5 22.5 0.3
5.71 metres of rafter
$ python3 rafty.py 5 30 0.3
6.07 metres of rafter
$ python3 rafty.py 5 40 0.3
6.83 metres of rafter
$ python3 rafty.py 5 45 0.3
7.37 metres of rafter
```

## As a module

The function behind `rafty` can be called directly:

```python
>>> from rafty import calc
>>> calc(3.0, 30.0, 0.3)
3.76
```

