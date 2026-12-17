"""Advent of Code 2015 Day 4: The Ideal Stocking Stuffer."""

import hashlib


def solve(text):
    key = text.strip()
    five = None
    six = None
    n = 0
    while six is None:
        h = hashlib.md5((key + str(n)).encode()).hexdigest()
        if five is None and h.startswith("00000"):
            five = n
        if h.startswith("000000"):
            six = n
        n += 1
    return five, six


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
