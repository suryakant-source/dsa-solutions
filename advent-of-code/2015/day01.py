"""Advent of Code 2015 Day 1: Not Quite Lisp."""


def solve(text):
    s = text.strip()
    floor = 0
    first_basement = None
    for i, ch in enumerate(s, 1):
        if ch == "(":
            floor += 1
        elif ch == ")":
            floor -= 1
        if first_basement is None and floor == -1:
            first_basement = i
    return floor, first_basement


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
