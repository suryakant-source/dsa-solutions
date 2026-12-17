#!/usr/bin/env python3
"""AoC 2022 Day 25: Full of Hot Air (day 25 has a single part)."""
import sys

DIG = {"=": -2, "-": -1, "0": 0, "1": 1, "2": 2}


def to_dec(s):
    v = 0
    for ch in s:
        v = v * 5 + DIG[ch]
    return v


def to_snafu(n):
    out = []
    while n:
        r = n % 5
        n //= 5
        if r <= 2:
            out.append(str(r))
        else:
            out.append("=" if r == 3 else "-")
            n += 1
    return "".join(reversed(out)) or "0"


def main():
    total = sum(to_dec(l.strip()) for l in open("input.txt").read().splitlines() if l.strip())
    print("Part 1:", to_snafu(total))


if __name__ == "__main__":
    main()
