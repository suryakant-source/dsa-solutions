"""Advent of Code 2016 Day 6: Signals and Noise."""

from collections import Counter


def solve(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    columns = list(zip(*lines))
    part1 = "".join(Counter(col).most_common(1)[0][0] for col in columns)
    part2 = "".join(Counter(col).most_common()[-1][0] for col in columns)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
