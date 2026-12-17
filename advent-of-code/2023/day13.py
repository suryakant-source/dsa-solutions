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


def smudged_mirror(lines):
    n = len(lines)
    width = len(lines[0])
    for i in range(1, n):
        size = min(i, n - i)
        diff = 0
        for k in range(size):
            a, b = lines[i - 1 - k], lines[i + k]
            diff += sum(1 for x, y in zip(a, b) if x != y)
            if diff > 1:
                break
        if diff == 1:
            return i
    return 0


def score_two(pattern):
    horizontal = smudged_mirror(pattern)
    if horizontal:
        return 100 * horizontal
    columns = ["".join(row[c] for row in pattern) for c in range(len(pattern[0]))]
    return smudged_mirror(columns)


def part_two(patterns):
    return sum(score_two(pattern) for pattern in patterns)


def part_one(patterns):
    return sum(score(pattern) for pattern in patterns)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    patterns = parse(text)
    print("part 1:", part_one(patterns))
    print("part 2:", part_two(patterns))


if __name__ == "__main__":
    main()
