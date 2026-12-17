"""Advent of Code 2026, day 10."""

import sys
from collections import deque
from pathlib import Path


def parse(text):
    regions = []
    current = []
    for line in text.split("\n"):
        if line.strip():
            current.append(line.rstrip())
        elif current:
            regions.append(current)
            current = []
    if current:
        regions.append(current)
    return regions


def bfs(grid, start):
    rows, cols = len(grid), len(grid[0])
    dist = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in dist:
                if grid[nr][nc] != "#":
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
    return dist


def region_cost(grid):
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    dists = [bfs(grid, r) for r in robots]
    n = len(robots)
    cost = [[dists[i].get(s, 10**9) for s in shelters] for i in range(n)]
    best = {0: 0}
    for i in range(n):
        nxt = {}
        for mask, total in best.items():
            for j in range(len(shelters)):
                if mask & (1 << j):
                    continue
                nmask = mask | (1 << j)
                value = total + cost[i][j]
                if value < nxt.get(nmask, 10**18):
                    nxt[nmask] = value
        best = nxt
    return min(best.values())


def part_one(regions):
    total = 1
    for grid in regions:
        total *= region_cost(grid)
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(parse(text)))


if __name__ == "__main__":
    main()
