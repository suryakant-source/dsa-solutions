#!/usr/bin/env python3
"""AoC 2022 Day 4: Camp Cleanup."""
import sys


def main():
    p1 = p2 = 0
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        a, b = line.split(",")
        a1, a2 = map(int, a.split("-"))
        b1, b2 = map(int, b.split("-"))
        if (a1 <= b1 and b2 <= a2) or (b1 <= a1 and a2 <= b2):
            p1 += 1
        if max(a1, b1) <= min(a2, b2):
            p2 += 1
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
