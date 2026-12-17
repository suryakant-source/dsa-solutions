"""Advent of Code 2023, day 23."""

import sys
from pathlib import Path

sys.setrecursionlimit(100000)

SLOPES = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}


def parse(text):
    return [line for line in text.split("\n") if line.strip()]


def neighbours(grid, r, c, slippery=True):
    rows, cols = len(grid), len(grid[0])
    ch = grid[r][c]
    if slippery and ch in SLOPES:
        dr, dc = SLOPES[ch]
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            return [(nr, nc)]
        return []
    out = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            out.append((nr, nc))
    return out


def longest(grid, slippery=True):
    rows, cols = len(grid), len(grid[0])
    start = (0, grid[0].index("."))
    end = (rows - 1, grid[rows - 1].index("."))
    best = 0
    seen = {start}

    def walk(pos, dist):
        nonlocal best
        if pos == end:
            best = max(best, dist)
            return
        for nxt in neighbours(grid, pos[0], pos[1], slippery):
            if nxt in seen:
                continue
            seen.add(nxt)
            walk(nxt, dist + 1)
            seen.discard(nxt)

    walk(start, 0)
    return best


def compress(grid):
    rows, cols = len(grid), len(grid[0])
    start = (0, grid[0].index("."))
    end = (rows - 1, grid[rows - 1].index("."))
    nodes = {start, end}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                continue
            if len(neighbours(grid, r, c, False)) >= 3:
                nodes.add((r, c))
    graph = {node: [] for node in nodes}
    for node in nodes:
        stack = [(node, None, 0)]
        seen = {node}
        while stack:
            pos, prev, dist = stack.pop()
            for nxt in neighbours(grid, pos[0], pos[1], False):
                if nxt == prev:
                    continue
                if nxt in seen:
                    continue
                if nxt in nodes:
                    graph[node].append((nxt, dist + 1))
                    seen.add(nxt)
                    continue
                seen.add(nxt)
                stack.append((nxt, pos, dist + 1))
    return graph, start, end


def part_two(grid):
    graph, start, end = compress(grid)
    best = 0
    seen = {start}

    def walk(node, dist):
        nonlocal best
        if node == end:
            best = max(best, dist)
            return
        for nxt, length in graph[node]:
            if nxt in seen:
                continue
            seen.add(nxt)
            walk(nxt, dist + length)
            seen.discard(nxt)

    walk(start, 0)
    return best


def part_one(grid):
    return longest(grid, True)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid = parse(text)
    print("part 1:", part_one(grid))
    print("part 2:", part_two(grid))


if __name__ == "__main__":
    main()
