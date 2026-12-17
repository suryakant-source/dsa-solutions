#!/usr/bin/env python3
"""AoC 2022 Day 1: Calorie Counting."""
import sys


def main():
    text = open("input.txt").read()
    totals = []
    for block in text.split("\n\n"):
        nums = [int(x) for x in block.split()]
        if nums:
            totals.append(sum(nums))
    totals.sort(reverse=True)
    print("Part 1:", totals[0])
    print("Part 2:", sum(totals[:3]))


if __name__ == "__main__":
    main()
