"""Advent of Code 2017 Day 19: A Series of Tubes."""


def solve(text):
    grid = text.splitlines()
    width = max(len(row) for row in grid)
    grid = [row.ljust(width) for row in grid]
    x = grid[0].index("|")
    y = 0
    dx, dy = 0, 1
    letters = []
    steps = 0
    while True:
        ch = grid[y][x]
        if ch == " ":
            break
        if ch.isalpha():
            letters.append(ch)
        if ch == "+":
            if dx == 0:
                for ndx, ndy in ((-1, 0), (1, 0)):
                    nx, ny = x + ndx, y + ndy
                    if 0 <= nx < width and 0 <= ny < len(grid) and grid[ny][nx] != " ":
                        dx, dy = ndx, ndy
                        break
            else:
                for ndx, ndy in ((0, -1), (0, 1)):
                    nx, ny = x + ndx, y + ndy
                    if 0 <= nx < width and 0 <= ny < len(grid) and grid[ny][nx] != " ":
                        dx, dy = ndx, ndy
                        break
        x += dx
        y += dy
        steps += 1
        if not (0 <= x < width and 0 <= y < len(grid)):
            break
    return "".join(letters), steps


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
