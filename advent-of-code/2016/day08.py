"""Advent of Code 2016 Day 8: Two-Factor Authentication."""

import re


def new_screen(width, height):
    return [[False] * width for _ in range(height)]


def apply(screen, line):
    height = len(screen)
    width = len(screen[0])
    if line.startswith("rect "):
        a, b = line[5:].split("x")
        for y in range(int(b)):
            for x in range(int(a)):
                screen[y][x] = True
    elif line.startswith("rotate row"):
        y, n = [int(v) for v in re.findall(r"\d+", line)]
        row = screen[y]
        n %= width
        screen[y] = row[-n:] + row[:-n] if n else row
    else:
        x, n = [int(v) for v in re.findall(r"\d+", line)]
        n %= height
        column = [screen[y][x] for y in range(height)]
        column = column[-n:] + column[:-n] if n else column
        for y in range(height):
            screen[y][x] = column[y]


def render(screen):
    return "\n".join("".join("#" if c else "." for c in row) for row in screen)


def solve(text, width=50, height=6):
    screen = new_screen(width, height)
    for line in text.splitlines():
        if line.strip():
            apply(screen, line.strip())
    lit = sum(sum(1 for c in row if c) for row in screen)
    return lit, render(screen)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:")
    print(p2)


if __name__ == "__main__":
    main()
