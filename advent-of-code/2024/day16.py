"""Advent of Code 2024, day 16."""

import heapq
import sys
from collections import defaultdict
from pathlib import Path

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def parse(text):
    return [list(line.strip()) for line in text.strip().split("\n") if line.strip()]


def find(grid, ch):
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == ch:
                return r, c
    raise ValueError(ch)


def best_scores(grid):
    start = find(grid, "S")
    goal = find(grid, "E")
    dist = {(start[0], start[1], 1): 0}
    prev = defaultdict(set)
    heap = [(0, start[0], start[1], 1)]
    best = None
    while heap:
        score, r, c, d = heapq.heappop(heap)
        if best is not None and score > best:
            break
        if (r, c) == goal:
            best = score
            continue
        if score > dist.get((r, c, d), 10**18):
            continue
        for nd in ((d + 1) % 4, (d - 1) % 4):
            key = (r, c, nd)
            cost = score + 1000
            if cost < dist.get(key, 10**18):
                dist[key] = cost
                prev[key].add((r, c, d))
                heapq.heappush(heap, (cost, r, c, nd))
        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if grid[nr][nc] != "#":
            key = (nr, nc, d)
            cost = score + 1
            if cost < dist.get(key, 10**18):
                dist[key] = cost
                prev[key].add((r, c, d))
                heapq.heappush(heap, (cost, nr, nc, d))
    return dist, prev, goal, best


def part_one(grid):
    return best_scores(grid)[3]


def part_two(grid):
    dist, _, goal, best = best_scores(grid)
    stack = [key for key in dist if (key[0], key[1]) == goal and dist[key] == best]
    seen = set(stack)
    tiles = set()
    while stack:
        r, c, d = stack.pop()
        tiles.add((r, c))
        here = dist[(r, c, d)]
        for nd in ((d + 1) % 4, (d - 1) % 4):
            key = (r, c, nd)
            if dist.get(key, 10**18) + 1000 == here and key not in seen:
                seen.add(key)
                stack.append(key)
        dr, dc = DIRS[d]
        key = (r - dr, c - dc, d)
        if dist.get(key, 10**18) + 1 == here and key not in seen:
            seen.add(key)
            stack.append(key)
    return len(tiles)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
