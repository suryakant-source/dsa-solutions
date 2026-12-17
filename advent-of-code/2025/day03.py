"""Advent of Code 2025, day 3."""

import sys
from pathlib import Path


def best(bank, count):
    drop = len(bank) - count
    stack = []
    for digit in bank:
        while drop and stack and stack[-1] < digit:
            stack.pop()
            drop -= 1
        stack.append(digit)
    if drop:
        stack = stack[:-drop]
    return int("".join(stack))


def part_one(text):
    return sum(best(line.strip(), 2) for line in text.strip().split("\n") if line.strip())


def part_two(text):
    return sum(best(line.strip(), 12) for line in text.strip().split("\n") if line.strip())


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
