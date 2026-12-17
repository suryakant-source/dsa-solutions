#!/usr/bin/env python3
"""AoC 2020 Day 1: Report Repair."""
import sys


def main():
    nums = [int(l) for l in open("input.txt").read().split() if l.strip()]
    s = set(nums)
    p1 = next(a * b for a in nums for b in s if a + b == 2020 and a <= b)
    p2 = next(a * b * c for a in nums for b in s for c in s if a + b + c == 2020)
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
