"""Advent of Code 2025, day 2."""

import sys
from pathlib import Path


def parse(text):
    ranges = []
    for part in text.strip().replace("\n", "").split(","):
        if part:
            lo, hi = part.split("-")
            ranges.append((int(lo), int(hi)))
    return ranges


def doubled(value):
    s = str(value)
    return len(s) % 2 == 0 and s[: len(s) // 2] == s[len(s) // 2 :]


def repeated(value):
    s = str(value)
    n = len(s)
    for size in range(1, n // 2 + 1):
        if n % size == 0 and s[:size] * (n // size) == s:
            return True
    return False


def part_one(ranges):
    total = 0
    for lo, hi in ranges:
        for value in range(lo, hi + 1):
            if doubled(value):
                total += value
    return total


def part_two(ranges):
    total = 0
    for lo, hi in ranges:
        for value in range(lo, hi + 1):
            if repeated(value):
                total += value
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    ranges = parse(text)
    print("part 1:", part_one(ranges))
    print("part 2:", part_two(ranges))


if __name__ == "__main__":
    main()
