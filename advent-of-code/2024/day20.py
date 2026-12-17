"""Advent of Code 2024, day 20."""

import sys
from collections import deque
from pathlib import Path


def parse(text):
    return [line.strip() for line in text.strip().split("\n") if line.strip()]


def distances(grid):
    start = goal = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                goal = (r, c)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return dist, goal


def count_cheats(grid, limit, threshold):
    dist, goal = distances(grid)
    cells = list(dist)
    total = 0
    for i in range(len(cells)):
        r1, c1 = cells[i]
        for j in range(len(cells)):
            r2, c2 = cells[j]
            gap = abs(r1 - r2) + abs(c1 - c2)
            if gap <= limit and dist[cells[j]] - dist[cells[i]] - gap >= threshold:
                total += 1
    return total


def part_one(grid, threshold=100):
    return count_cheats(grid, 2, threshold)


def part_two(grid, threshold=100):
    return count_cheats(grid, 20, threshold)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
