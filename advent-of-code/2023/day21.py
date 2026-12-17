"""Advent of Code 2023, day 21."""

import sys
from collections import deque
from pathlib import Path


def parse(text):
    return [line for line in text.split("\n") if line.strip()]


def reachable(grid, steps):
    rows, cols = len(grid), len(grid[0])
    start = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return sum(1 for d in dist.values() if d <= steps and (steps - d) % 2 == 0)


def part_one(grid, steps=64):
    return reachable(grid, steps)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))


if __name__ == "__main__":
    main()
