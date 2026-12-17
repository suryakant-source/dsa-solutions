#!/usr/bin/env python3
"""AoC 2021 Day 8: Seven Segment Search."""
import sys


def decode(patterns, output):
    by_len = {}
    for p in patterns:
        by_len.setdefault(len(p), []).append(p)
    one, seven, four, eight = by_len[2][0], by_len[3][0], by_len[4][0], by_len[7][0]
    nine = next(p for p in by_len[6] if four <= p)
    zero = next(p for p in by_len[6] if p != nine and one <= p)
    six = next(p for p in by_len[6] if p != nine and p != zero)
    three = next(p for p in by_len[5] if one <= p)
    five = next(p for p in by_len[5] if p != three and p <= nine)
    two = next(p for p in by_len[5] if p != three and p != five)
    table = {one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, zero: 0}
    return int("".join(str(table[o]) for o in output))


def main():
    entries = []
    for line in open("input.txt").read().splitlines():
        if not line.strip():
            continue
        left, right = line.split(" | ")
        entries.append(([frozenset(p) for p in left.split()],
                        [frozenset(p) for p in right.split()]))
    print("Part 1:", sum(1 for _, out in entries for o in out if len(o) in (2, 3, 4, 7)))
    print("Part 2:", sum(decode(p, o) for p, o in entries))


if __name__ == "__main__":
    main()
