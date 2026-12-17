"""Advent of Code 2016 Day 2: Bathroom Security."""

SQUARE = ["123", "456", "789"]
DIAMOND = ["  1  ", " 234 ", "56789", " ABC ", "  D  "]


def positions(pad):
    return {(x, y): pad[y][x] for y in range(len(pad)) for x in range(len(pad[y]))
            if pad[y][x] != " "}


def code(pad, lines):
    where = positions(pad)
    start = [k for k, v in where.items() if v == "5"][0]
    x, y = start
    out = []
    for line in lines:
        for ch in line.strip():
            nx, ny = x, y
            if ch == "U":
                ny -= 1
            elif ch == "D":
                ny += 1
            elif ch == "L":
                nx -= 1
            elif ch == "R":
                nx += 1
            if (nx, ny) in where:
                x, y = nx, ny
        out.append(where[(x, y)])
    return "".join(out)


def solve(text):
    lines = [line for line in text.splitlines() if line.strip()]
    return code(SQUARE, lines), code(DIAMOND, lines)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
