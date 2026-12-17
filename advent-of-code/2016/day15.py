"""Advent of Code 2016 Day 15: Timing is Everything."""

import re


def parse(text):
    discs = []
    for line in text.splitlines():
        m = re.search(r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)", line)
        if m:
            discs.append((int(m.group(1)), int(m.group(2)), int(m.group(3))))
    return discs


def first_time(discs):
    period = discs[0][1]
    start = (-discs[0][2] - discs[0][0]) % period
    t = start
    while True:
        if all((position + t + number) % size == 0 for number, size, position in discs):
            return t
        t += period


def solve(text, extra=None):
    discs = parse(text)
    part1 = first_time(discs)
    if extra is None:
        extra = (len(discs) + 1, 11, 0)
    part2 = first_time(discs + [extra])
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
