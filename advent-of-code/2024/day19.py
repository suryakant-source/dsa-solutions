"""Advent of Code 2024, day 19."""

import sys
from pathlib import Path


def parse(text):
    head, tail = text.strip().split("\n\n")
    patterns = [p.strip() for p in head.split(",")]
    designs = [line.strip() for line in tail.split("\n") if line.strip()]
    return patterns, designs


def ways(design, patterns):
    n = len(design)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(n):
        if dp[i] == 0:
            continue
        for pattern in patterns:
            if design.startswith(pattern, i):
                dp[i + len(pattern)] += dp[i]
    return dp[n]


def part_one(patterns, designs):
    return sum(1 for design in designs if ways(design, patterns) > 0)


def part_two(patterns, designs):
    return sum(ways(design, patterns) for design in designs)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    patterns, designs = parse(text)
    print("part 1:", part_one(patterns, designs))
    print("part 2:", part_two(patterns, designs))


if __name__ == "__main__":
    main()
