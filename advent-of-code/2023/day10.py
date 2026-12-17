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


def part_two(grid):
    rows, cols = len(grid), len(grid[0])
    loop = distances(grid)
    fine = [[0] * (3 * cols) for _ in range(3 * rows)]
    for (r, c), _ in loop.items():
        dirs = set()
        if grid[r][c] == "S":
            for nr, nc in neighbours(grid, r, c):
                dirs.add((nr - r, nc - c))
        else:
            dirs = set(PIPES[grid[r][c]])
        fr, fc = 3 * r + 1, 3 * c + 1
        fine[fr][fc] = 1
        for dr, dc in dirs:
            fine[fr + dr][fc + dc] = 1
    seen = [[False] * (3 * cols) for _ in range(3 * rows)]
    stack = [(0, 0)]
    seen[0][0] = True
    while stack:
        r, c = stack.pop()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < 3 * rows and 0 <= nc < 3 * cols and not seen[nr][nc] and fine[nr][nc] == 0:
                seen[nr][nc] = True
                stack.append((nr, nc))
    total = 0
    for r in range(rows):
        for c in range(cols):
            if (r, c) in loop:
                continue
            if not seen[3 * r + 1][3 * c + 1]:
                total += 1
    return total


def part_one(grid):
    return max(distances(grid).values())


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
