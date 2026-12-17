"""Advent of Code 2023, day 18."""

import sys
from pathlib import Path

STEPS = {"R": (0, 1), "L": (0, -1), "D": (1, 0), "U": (-1, 0)}
HEX_DIR = {"0": "R", "1": "D", "2": "L", "3": "U"}


def parse(text):
    plan = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        plan.append((parts[0], int(parts[1]), parts[2].strip("(#)")))
    return plan


def area(instructions):
    r = c = 0
    perimeter = 0
    total = 0
    for direction, count in instructions:
        dr, dc = STEPS[direction]
        nr, nc = r + dr * count, c + dc * count
        total += r * nc - nr * c
        perimeter += count
        r, c = nr, nc
    return abs(total) // 2 + perimeter // 2 + 1


def part_one(plan):
    return area([(direction, count) for direction, count, _ in plan])


def part_two(plan):
    instructions = []
    for _, _, colour in plan:
        instructions.append((HEX_DIR[colour[-1]], int(colour[:-1], 16)))
    return area(instructions)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    plan = parse(text)
    print("part 1:", part_one(plan))
    print("part 2:", part_two(plan))


if __name__ == "__main__":
    main()
