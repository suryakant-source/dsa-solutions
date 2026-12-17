"""Advent of Code 2016 Day 3: Squares With Three Sides."""


def possible(a, b, c):
    return a + b > c and a + c > b and b + c > a


def solve(text):
    rows = [[int(x) for x in line.split()] for line in text.splitlines() if line.strip()]
    part1 = sum(1 for r in rows if possible(*r))
    part2 = 0
    for i in range(0, len(rows) - 2, 3):
        for col in range(3):
            if possible(rows[i][col], rows[i + 1][col], rows[i + 2][col]):
                part2 += 1
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
