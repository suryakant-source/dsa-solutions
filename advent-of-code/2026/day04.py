"""Advent of Code 2026, day 4."""

import sys
from pathlib import Path

COLORS = "roygbv"


def shortest_pattern(code):
    n = len(code)
    for size in range(1, n + 1):
        fixed = {}
        for i, ch in enumerate(code):
            if ch == "?":
                continue
            slot = i % size
            if slot in fixed and fixed[slot] != ch:
                break
            fixed[slot] = ch
        else:
            return size
    return n


def part_one(codes):
    return sum(shortest_pattern(c) for c in codes)


def shortest_period(code):
    n = len(code)
    vals = [COLORS.find(ch) for ch in code]
    for size in range(1, n + 1):
        ok = True
        for i in range(n - size):
            a = vals[i]
            b = vals[i + size]
            if a >= 0 and b >= 0 and a != b:
                ok = False
                break
        if ok:
            return size
    return n


def part_two(text):
    return shortest_period("".join(text.split()))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    codes = [line.strip() for line in text.split("\n") if line.strip()]
    print("part 1:", part_one(codes))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
