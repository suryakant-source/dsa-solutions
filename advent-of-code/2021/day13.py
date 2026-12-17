#!/usr/bin/env python3
"""AoC 2021 Day 13: Transparent Origami.

Part 2 prints the folded sheet and reads the eight letters off it with a
built-in block font; a glyph the font does not know shows as ? and the grid
printed above it is the truth.
"""
import sys

FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#"],
    "B": ["####.", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", ".###."],
    "H": ["#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "###..", "#..#.", "#...#", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#.#.#", ".###.", "....#"],
    "R": ["####.", "#...#", "#...#", "####.", "#..#.", "#...#"],
    "S": [".####", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#####"],
}


def fold(dots, axis, v):
    out = set()
    for x, y in dots:
        if axis == "y" and y > v:
            y = 2 * v - y
        elif axis == "x" and x > v:
            x = 2 * v - x
        out.add((x, y))
    return out


def ocr(grid):
    H = len(grid)
    cols = [c for c in range(len(grid[0])) if any(grid[r][c] == "#" for r in range(H))]
    runs = []
    for c in cols:
        if runs and c == runs[-1][1] + 1:
            runs[-1][1] = c
        else:
            runs.append([c, c])
    out = ""
    for a, b in runs:
        w = b - a + 1
        cells = {(r, c - a) for r in range(H) for c in range(a, b + 1) if grid[r][c] == "#"}
        letter = "?"
        for name, rows in FONT.items():
            if len(rows) != H:
                continue
            fw = len(rows[0])
            for off in range(w - fw + 1):
                if {(r, c + off) for r in range(H) for c in range(fw) if rows[r][c] == "#"} == cells:
                    letter = name
                    break
            if letter != "?":
                break
        out += letter
    return out


def main():
    raw = open("input.txt").read().split("\n\n")
    dots = set()
    for line in raw[0].splitlines():
        if line.strip():
            x, y = line.split(",")
            dots.add((int(x), int(y)))
    folds = []
    for line in raw[1].splitlines():
        if line.strip():
            axis, v = line.split()[-1].split("=")
            folds.append((axis, int(v)))
    first = fold(dots, folds[0][0], folds[0][1])
    print("Part 1:", len(first))
    for axis, v in folds:
        dots = fold(dots, axis, v)
    W = max(x for x, _ in dots) + 1
    H = max(y for _, y in dots) + 1
    grid = ["".join("#" if (x, y) in dots else "." for x in range(W)) for y in range(H)]
    for row in grid:
        print(row)
    print("Part 2:", ocr(grid))


if __name__ == "__main__":
    main()
