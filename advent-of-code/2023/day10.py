"""Advent of Code 2023, day 10."""

import sys
from collections import deque
from pathlib import Path

PIPES = {
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
    "7": [(1, 0), (0, -1)],
    "F": [(1, 0), (0, 1)],
}


def parse(text):
    return [line for line in text.split("\n") if line.strip()]


def find_start(grid):
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                return r, c
    raise ValueError("no start")


def neighbours(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    ch = grid[r][c]
    if ch == "S":
        steps = PIPES["|"] + PIPES["-"] + PIPES["L"] + PIPES["J"] + PIPES["7"] + PIPES["F"]
        seen = set()
        out = []
        for dr, dc in steps:
            if (dr, dc) in seen:
                continue
            seen.add((dr, dc))
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] in PIPES:
                back = (-dr, -dc)
                if back in PIPES[grid[nr][nc]]:
                    out.append((nr, nc))
        return out
    return [(r + dr, c + dc) for dr, dc in PIPES[ch]]


def distances(grid):
    start = find_start(grid)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for nr, nc in neighbours(grid, r, c):
            if (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist


def part_one(grid):
    return max(distances(grid).values())


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))


if __name__ == "__main__":
    main()
