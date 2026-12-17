"""Advent of Code 2024, day 1."""

import sys
from collections import Counter
from pathlib import Path


def parse(text):
    left, right = [], []
    for line in text.strip().split("\n"):
        if line.strip():
            a, b = line.split()
            left.append(int(a))
            right.append(int(b))
    return left, right


def part_one(left, right):
    return sum(abs(a - b) for a, b in zip(sorted(left), sorted(right)))


def part_two(left, right):
    counts = Counter(right)
    return sum(value * counts[value] for value in left)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    left, right = parse(text)
    print("part 1:", part_one(left, right))
    print("part 2:", part_two(left, right))


if __name__ == "__main__":
    main()
