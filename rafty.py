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
