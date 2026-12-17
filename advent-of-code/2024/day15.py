"""Advent of Code 2024, day 15."""

import sys
from pathlib import Path

DIRS = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}


def parse(text):
    head, tail = text.strip().split("\n\n")
    grid = [list(line) for line in head.split("\n") if line.strip()]
    moves = "".join(line.strip() for line in tail.split("\n"))
    return grid, moves


def find_robot(grid):
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "@":
                return r, c
    raise ValueError("no robot")


def part_one(grid, moves):
    grid = [row[:] for row in grid]
    r, c = find_robot(grid)
    for move in moves:
        dr, dc = DIRS[move]
        nr, nc = r + dr, c + dc
        if grid[nr][nc] == "#":
            continue
        if grid[nr][nc] == "O":
            br, bc = nr, nc
            while grid[br][bc] == "O":
                br += dr
                bc += dc
            if grid[br][bc] == "#":
                continue
            grid[br][bc] = "O"
        grid[r][c] = "."
        grid[nr][nc] = "@"
        r, c = nr, nc
    return sum(100 * r + c for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "O")


def widen(grid):
    out = []
    for row in grid:
        line = []
        for ch in row:
            if ch == "#":
                line.extend(["#", "#"])
            elif ch == "O":
                line.extend(["[", "]"])
            elif ch == "@":
                line.extend(["@", "."])
            else:
                line.extend([".", "."])
        out.append(line)
    return out


def pushed_cells(grid, r, c, dr):
    cells = {c}
    moving = set()
    row = r
    while cells:
        row += dr
        found = set()
        for cc in cells:
            ch = grid[row][cc]
            if ch == "#":
                return None
            if ch in "[]":
                found.add(cc)
                found.add(cc + 1 if ch == "[" else cc - 1)
        for cc in found:
            moving.add((row, cc))
        cells = found
    return moving


def part_two(grid, moves):
    grid = widen(grid)
    r, c = find_robot(grid)
    for move in moves:
        dr, dc = DIRS[move]
        if dr == 0:
            nc = c + dc
            if grid[r][nc] == "#":
                continue
            if grid[r][nc] in "[]":
                scan = nc
                cells = []
                while grid[r][scan] in "[]":
                    cells.append(scan)
                    scan += dc
                if grid[r][scan] == "#":
                    continue
                for cc in (sorted(cells, reverse=True) if dc > 0 else sorted(cells)):
                    grid[r][cc + dc] = grid[r][cc]
                    grid[r][cc] = "."
            grid[r][c] = "."
            grid[r][nc] = "@"
            c = nc
        else:
            moving = pushed_cells(grid, r, c, dr)
            if moving is None:
                continue
            rows = sorted({row for row, _ in moving}, reverse=(dr > 0))
            for row in rows:
                for cc in sorted(cc for rr, cc in moving if rr == row):
                    grid[row + dr][cc] = grid[row][cc]
                    grid[row][cc] = "."
            grid[r][c] = "."
            grid[r + dr][c] = "@"
            r = r + dr
    return sum(100 * r + c for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "[")


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    grid, moves = parse(text)
    print("part 1:", part_one(grid, moves))
    print("part 2:", part_two(grid, moves))


if __name__ == "__main__":
    main()
