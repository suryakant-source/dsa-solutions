"""Advent of Code 2024, day 10."""

import sys
from collections import deque
from pathlib import Path


def parse(text):
    return [[int(ch) for ch in line.strip()] for line in text.strip().split("\n") if line.strip()]


def reachable(grid, start):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    peaks = set()
    paths = 0
    stack = [start]
    while stack:
        r, c = stack.pop()
        height = grid[r][c]
        if height == 9:
            peaks.add((r, c))
            paths += 1
            continue
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == height + 1:
                stack.append((nr, nc))
    return len(peaks), paths


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    part1 = part2 = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0:
                peaks, paths = reachable(grid, (r, c))
                part1 += peaks
                part2 += paths
    return part1, part2


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    a, b = solve(parse(text))
    print("part 1:", a)
    print("part 2:", b)


if __name__ == "__main__":
    main()
