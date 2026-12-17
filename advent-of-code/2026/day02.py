"""Advent of Code 2026, day 2."""

import sys
from collections import Counter
from pathlib import Path

COLORS = "roygbv"


def distance(current, color):
    step = (COLORS.index(color) - COLORS.index(current)) % len(COLORS)
    return step if step else len(COLORS)


def part_one(program):
    current = "r"
    total = 0
    for color in program:
        total += distance(current, color)
        current = color
    return total


def part_two(program):
    counts = Counter(program)
    current = "r"
    total = 0
    for _ in range(len(program)):
        color = max((c for c in COLORS if counts[c]), key=lambda c: distance(current, c))
        total += distance(current, color)
        counts[color] -= 1
        current = color
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    program = path.read_text().strip() if path.exists() else sys.stdin.read().strip()
    print("part 1:", part_one(program))
    print("part 2:", part_two(program))


if __name__ == "__main__":
    main()
