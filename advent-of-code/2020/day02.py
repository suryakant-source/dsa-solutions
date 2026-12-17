#!/usr/bin/env python3
"""AoC 2020 Day 2: Password Philosophy."""
import re
import sys


def main():
    p1 = p2 = 0
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        lo, hi, ch, pw = re.match(r"(\d+)-(\d+) (\w): (\w+)", line).groups()
        lo, hi = int(lo), int(hi)
        if lo <= pw.count(ch) <= hi:
            p1 += 1
        a, b = pw[lo - 1] == ch, pw[hi - 1] == ch
        if a != b:
            p2 += 1
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
