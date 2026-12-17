"""Advent of Code 2023, day 13."""

import sys
from pathlib import Path


def parse(text):
    patterns = []
    for block in text.strip().split("\n\n"):
        rows = [line for line in block.strip().split("\n") if line.strip()]
        if rows:
            patterns.append(rows)
    return patterns


def mirror_index(lines):
    """Return 1-based index of the mirror line, or 0 when there is none."""
    n = len(lines)
    for i in range(1, n):
        size = min(i, n - i)
        if all(lines[i - 1 - k] == lines[i + k] for k in range(size)):
            return i
    return 0


def score(pattern):
    horizontal = mirror_index(pattern)
    if horizontal:
        return 100 * horizontal
    columns = ["".join(row[c] for row in pattern) for c in range(len(pattern[0]))]
    vertical = mirror_index(columns)
    return vertical


def part_one(patterns):
    return sum(score(pattern) for pattern in patterns)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    patterns = parse(text)
    print("part 1:", part_one(patterns))


if __name__ == "__main__":
    main()
