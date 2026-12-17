"""Advent of Code 2015 Day 3: Perfectly Spherical Houses in a Vacuum."""


def visited(moves):
    x = y = 0
    seen = {(0, 0)}
    for c in moves:
        if c == "^":
            y += 1
        elif c == "v":
            y -= 1
        elif c == ">":
            x += 1
        elif c == "<":
            x -= 1
        seen.add((x, y))
    return seen


def solve(text):
    s = text.strip()
    part1 = len(visited(s))
    part2 = len(visited(s[0::2]) | visited(s[1::2]))
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
