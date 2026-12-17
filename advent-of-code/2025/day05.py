"""Advent of Code 2025, day 5."""

import sys
from pathlib import Path


def parse(text):
    head, tail = text.strip().split("\n\n")
    ranges = []
    for line in head.strip().split("\n"):
        if line.strip():
            lo, hi = line.split("-")
            ranges.append((int(lo), int(hi)))
    ids = [int(x) for x in tail.split() if x.strip()]
    return ranges, ids


def part_one(ranges, ids):
    return sum(1 for value in ids if any(lo <= value <= hi for lo, hi in ranges))


def part_two(ranges):
    merged = []
    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return sum(hi - lo + 1 for lo, hi in merged)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    ranges, ids = parse(text)
    print("part 1:", part_one(ranges, ids))
    print("part 2:", part_two(ranges))


if __name__ == "__main__":
    main()
