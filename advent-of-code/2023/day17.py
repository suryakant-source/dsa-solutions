"""Advent of Code 2023, day 17."""

import heapq
import sys
from pathlib import Path


def parse(text):
    return [[int(ch) for ch in line.strip()] for line in text.split("\n") if line.strip()]


def shortest(grid, min_steps, max_steps):
    rows, cols = len(grid), len(grid[0])
    best = {}
    heap = []
    for dr, dc in ((1, 0), (0, 1)):
        heapq.heappush(heap, (0, 0, 0, dr, dc, 0))
    while heap:
        cost, r, c, dr, dc, steps = heapq.heappop(heap)
        if r == rows - 1 and c == cols - 1 and steps >= min_steps:
            return cost
        key = (r, c, dr, dc, steps)
        if key in best and best[key] <= cost:
            continue
        best[key] = cost
        for ndr, ndc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            if (ndr, ndc) == (dr, dc):
                if steps == max_steps:
                    continue
                nsteps = steps + 1
            elif (ndr, ndc) == (-dr, -dc):
                continue
            else:
                if steps < min_steps and steps != 0:
                    continue
                nsteps = 1
            nr, nc = r + ndr, c + ndc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            heapq.heappush(heap, (cost + grid[nr][nc], nr, nc, ndr, ndc, nsteps))
    return None


def part_one(grid):
    return shortest(grid, 1, 3)


def part_two(grid):
    return shortest(grid, 4, 10)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
