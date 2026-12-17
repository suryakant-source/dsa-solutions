#!/usr/bin/env python3
"""AoC 2020 Day 5: Binary Boarding."""
import sys


def main():
    ids = []
    for line in open("input.txt").read().splitlines():
        line = line.strip()
        if not line:
            continue
        row = int(line[:7].replace("F", "0").replace("B", "1"), 2)
        col = int(line[7:].replace("L", "0").replace("R", "1"), 2)
        ids.append(row * 8 + col)
    print("Part 1:", max(ids))
    s = set(ids)
    seat = next((i for i in s if i + 1 not in s and i + 2 in s), None)
    print("Part 2:", seat + 1 if seat is not None else "none")


if __name__ == "__main__":
    main()
