"""Advent of Code 2025, day 6."""

import sys
from pathlib import Path


def parse(text):
    lines = [line for line in text.split("\n") if line.strip()]
    width = max(len(line) for line in lines)
    lines = [line.ljust(width) for line in lines]
    blocks = []
    start = None
    for c in range(width):
        blank = all(line[c] == " " for line in lines)
        if not blank and start is None:
            start = c
        elif blank and start is not None:
            blocks.append((start, c))
            start = None
    if start is not None:
        blocks.append((start, width))
    return lines, blocks


def part_one(text):
    lines, blocks = parse(text)
    total = 0
    for start, end in blocks:
        numbers = []
        for line in lines[:-1]:
            chunk = line[start:end].strip()
            if chunk:
                numbers.append(int(chunk))
        op = lines[-1][start:end].strip()
        value = numbers[0]
        for n in numbers[1:]:
            value = value + n if op == "+" else value * n
        total += value
    return total


def part_two(text):
    lines, blocks = parse(text)
    total = 0
    for start, end in blocks:
        op = lines[-1][start:end].strip()
        numbers = []
        for c in range(start, end):
            digits = "".join(line[c] for line in lines[:-1] if line[c] != " ").strip()
            if digits:
                numbers.append(int(digits))
        value = numbers[0]
        for n in numbers[1:]:
            value = value + n if op == "+" else value * n
        total += value
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
