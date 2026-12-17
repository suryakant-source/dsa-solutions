"""Advent of Code 2015 Day 18: Like a GIF For Your Yard."""


def step(grid, stuck):
    n = len(grid)
    new = [row[:] for row in grid]
    for y in range(n):
        for x in range(n):
            count = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < n and 0 <= xx < n and grid[yy][xx] == "#":
                        count += 1
            new[y][x] = "#" if (count == 3 or (grid[y][x] == "#" and count == 2)) else "."
    if stuck:
        for y, x in ((0, 0), (0, n - 1), (n - 1, 0), (n - 1, n - 1)):
            new[y][x] = "#"
    return new


def run(text, steps, stuck):
    grid = [list(line.strip()) for line in text.splitlines() if line.strip()]
    if stuck:
        n = len(grid)
        for y, x in ((0, 0), (0, n - 1), (n - 1, 0), (n - 1, n - 1)):
            grid[y][x] = "#"
    for _ in range(steps):
        grid = step(grid, stuck)
    return sum(row.count("#") for row in grid)


def solve(text, steps=100):
    return run(text, steps, False), run(text, steps, True)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
