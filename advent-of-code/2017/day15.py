"""Advent of Code 2017 Day 15: Dueling Generators."""

import re

FACTOR_A = 16807
FACTOR_B = 48271
MODULUS = 2147483647
MASK = 0xFFFF


def solve(text, pairs=40000000, pairs2=5000000):
    numbers = [int(v) for v in re.findall(r"\d+", text)]
    a, b = numbers[0], numbers[1]
    part1 = 0
    fa, fb, mod, mask = FACTOR_A, FACTOR_B, MODULUS, MASK
    for _ in range(pairs):
        a = a * fa % mod
        b = b * fb % mod
        if (a & mask) == (b & mask):
            part1 += 1

    a, b = numbers[0], numbers[1]
    part2 = 0
    matched = 0
    while matched < pairs2:
        a = a * fa % mod
        while a % 4:
            a = a * fa % mod
        b = b * fb % mod
        while b % 8:
            b = b * fb % mod
        matched += 1
        if (a & mask) == (b & mask):
            part2 += 1
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
