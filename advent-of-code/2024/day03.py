"""Advent of Code 2024, day 3."""

import re
import sys
from pathlib import Path


def part_one(text):
    return sum(int(a) * int(b) for a, b in re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", text))


def part_two(text):
    total = 0
    enabled = True
    for match in re.finditer(r"mul\((\d{1,3}),(\d{1,3})\)|do\(\)|don't\(\)", text):
        token = match.group(0)
        if token == "do()":
            enabled = True
        elif token == "don't()":
            enabled = False
        elif enabled:
            total += int(match.group(1)) * int(match.group(2))
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
