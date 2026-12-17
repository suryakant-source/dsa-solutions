"""Advent of Code 2026, day 3."""

import sys
from pathlib import Path


def parse(text):
    return [line.strip() for line in text.strip().split("\n") if line.strip()]


def part_one(grid):
    rows = len(grid)
    cols = len(grid[0])
    total = 0
    for c1 in range(cols):
        for c2 in range(c1 + 1, cols):
            width = c2 - c1
            for r in range(rows - width):
                if grid[r][c1] == "#" and grid[r][c2] == "#":
                    r2 = r + width
                    if grid[r2][c1] == "#" and grid[r2][c2] == "#":
                        total += 1
    return total


def part_two(grid):
    trees = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
    points = set(trees)
    total = 0
    for i in range(len(trees)):
        x1, y1 = trees[i][1], trees[i][0]
        for j in range(i + 1, len(trees)):
            x2, y2 = trees[j][1], trees[j][0]
            sx = x1 + x2
            sy = y1 + y2
            dx = y2 - y1
            dy = x2 - x1
            ax = sx - dx
            ay = sy + dy
            bx = sx + dx
            by = sy - dy
            if ax % 2 or ay % 2 or bx % 2 or by % 2:
                continue
            if (ay // 2, ax // 2) in points and (by // 2, bx // 2) in points:
                total += 1
    return total // 2


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
