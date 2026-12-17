"""Advent of Code 2015 Day 25: Let It Snow."""

import re

FIRST_CODE = 20151125
MULTIPLIER = 252533
MODULUS = 33554393


def code_at(row, col):
    diagonal = row + col - 1
    index = diagonal * (diagonal - 1) // 2 + col
    return FIRST_CODE * pow(MULTIPLIER, index - 1, MODULUS) % MODULUS


def solve(text):
    m = re.search(r"row\s+(\d+)\s*,\s*column\s+(\d+)", text)
    if m:
        row, col = int(m.group(1)), int(m.group(2))
    else:
        nums = [int(x) for x in re.findall(r"\d+", text)]
        row, col = nums[0], nums[1]
    return code_at(row, col), "single-part puzzle"


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
