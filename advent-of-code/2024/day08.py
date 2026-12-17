"""Advent of Code 2024, day 8."""

import sys
from collections import defaultdict
from pathlib import Path


def parse(text):
    grid = [line.strip() for line in text.strip().split("\n") if line.strip()]
    antennas = defaultdict(list)
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch not in ".#":
                antennas[ch].append((r, c))
    return grid, antennas


def part_one(grid, antennas):
    rows, cols = len(grid), len(grid[0])
    spots = set()
    for points in antennas.values():
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                r1, c1 = points[i]
                r2, c2 = points[j]
                for (r, c) in ((2 * r1 - r2, 2 * c1 - c2), (2 * r2 - r1, 2 * c2 - c1)):
                    if 0 <= r < rows and 0 <= c < cols:
                        spots.add((r, c))
    return len(spots)


def part_two(grid, antennas):
    rows, cols = len(grid), len(grid[0])
    spots = set()
    for points in antennas.values():
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                r1, c1 = points[i]
                r2, c2 = points[j]
                dr, dc = r2 - r1, c2 - c1
                r, c = r1, c1
                while 0 <= r < rows and 0 <= c < cols:
                    spots.add((r, c))
                    r += dr
                    c += dc
                r, c = r1, c1
                while 0 <= r < rows and 0 <= c < cols:
                    spots.add((r, c))
                    r -= dr
                    c -= dc
    return len(spots)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid, antennas = parse(text)
    print("part 1:", part_one(grid, antennas))
    print("part 2:", part_two(grid, antennas))


if __name__ == "__main__":
    main()
