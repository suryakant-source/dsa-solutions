"""Advent of Code 2018 Day 18: Settlers of The North Pole."""

from collections import Counter


def step(grid):
    height = len(grid)
    width = len(grid[0])
    new = []
    for y in range(height):
        row = []
        for x in range(width):
            counts = Counter()
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < width and 0 <= ny < height:
                        counts[grid[ny][nx]] += 1
            here = grid[y][x]
            if here == "." and counts["|"] >= 3:
                row.append("|")
            elif here == "|" and counts["#"] >= 3:
                row.append("#")
            elif here == "#" and (counts["#"] >= 1 and counts["|"] >= 1):
                row.append("#")
            elif here == "#":
                row.append(".")
            else:
                row.append(here)
        new.append("".join(row))
    return new


def value(grid):
    counts = Counter("".join(grid))
    return counts["|"] * counts["#"]


def solve(text, minutes=10, big=1000000000):
    grid = [line.strip() for line in text.splitlines() if line.strip()]
    for _ in range(minutes):
        grid = step(grid)
    part1 = value(grid)

    grid = [line.strip() for line in text.splitlines() if line.strip()]
    seen = {}
    minute = 0
    while minute < big:
        key = tuple(grid)
        if key in seen:
            period = minute - seen[key]
            jump = (big - minute) // period
            if jump:
                minute += jump * period
                continue
        seen[key] = minute
        grid = step(grid)
        minute += 1
    return part1, value(grid)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
