"""Advent of Code 2024, day 2."""

import sys
from pathlib import Path


def parse(text):
    return [[int(v) for v in line.split()] for line in text.strip().split("\n") if line.strip()]


def safe(levels):
    diffs = [b - a for a, b in zip(levels, levels[1:])]
    if not diffs:
        return False
    if any(d == 0 or abs(d) > 3 for d in diffs):
        return False
    return all(d > 0 for d in diffs) or all(d < 0 for d in diffs)


def part_one(reports):
    return sum(1 for report in reports if safe(report))


def part_two(reports):
    total = 0
    for report in reports:
        if safe(report):
            total += 1
            continue
        for i in range(len(report)):
            if safe(report[:i] + report[i + 1 :]):
                total += 1
                break
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    reports = parse(text)
    print("part 1:", part_one(reports))
    print("part 2:", part_two(reports))


if __name__ == "__main__":
    main()
