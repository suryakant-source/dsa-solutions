"""Advent of Code 2023, day 12."""

import sys
from functools import lru_cache
from pathlib import Path


def parse(text):
    rows = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        pattern, rest = line.split()
        rows.append((pattern, tuple(int(x) for x in rest.split(","))))
    return rows


def count(pattern, groups):
    n, m = len(pattern), len(groups)

    @lru_cache(maxsize=None)
    def walk(i, gi, run):
        if i == n:
            if gi == m and run == 0:
                return 1
            if gi == m - 1 and run == groups[gi]:
                return 1
            return 0
        total = 0
        options = ".#" if pattern[i] == "?" else pattern[i]
        for ch in options:
            if ch == "#":
                if gi < m and run < groups[gi]:
                    total += walk(i + 1, gi, run + 1)
            else:
                if run == 0:
                    total += walk(i + 1, gi, 0)
                elif gi < m and run == groups[gi]:
                    total += walk(i + 1, gi + 1, 0)
        return total

    return walk(0, 0, 0)


def part_two(rows):
    total = 0
    for pattern, groups in rows:
        big_pattern = "?".join([pattern] * 5)
        big_groups = groups * 5
        total += count(big_pattern, big_groups)
    return total


def part_one(rows):
    return sum(count(pattern, groups) for pattern, groups in rows)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    rows = parse(text)
    print("part 1:", part_one(rows))
    print("part 2:", part_two(rows))


if __name__ == "__main__":
    main()
