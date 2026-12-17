"""Advent of Code 2025, day 9."""

import sys
from pathlib import Path


def parse(text):
    points = []
    for line in text.strip().split("\n"):
        if line.strip():
            x, y = line.split(",")
            points.append((int(x), int(y)))
    return points


def part_one(points):
    best = 0
    for i in range(len(points)):
        x1, y1 = points[i]
        for j in range(i + 1, len(points)):
            x2, y2 = points[j]
            best = max(best, (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1))
    return best


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(parse(text)))


if __name__ == "__main__":
    main()
