#!/usr/bin/env python3
"""AoC 2021 Day 5: Hydrothermal Venture."""
import sys
from collections import defaultdict


def main():
    segs = []
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        a, b = line.split(" -> ")
        x1, y1 = map(int, a.split(","))
        x2, y2 = map(int, b.split(","))
        segs.append((x1, y1, x2, y2))

    def count(diag):
        pts = defaultdict(int)
        for x1, y1, x2, y2 in segs:
            if x1 == x2:
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    pts[(x1, y)] += 1
            elif y1 == y2:
                for x in range(min(x1, x2), max(x1, x2) + 1):
                    pts[(x, y1)] += 1
            elif diag:
                n = abs(x2 - x1)
                dx = 1 if x2 > x1 else -1
                dy = 1 if y2 > y1 else -1
                for k in range(n + 1):
                    pts[(x1 + dx * k, y1 + dy * k)] += 1
        return sum(1 for v in pts.values() if v >= 2)

    print("Part 1:", count(False))
    print("Part 2:", count(True))


if __name__ == "__main__":
    main()
