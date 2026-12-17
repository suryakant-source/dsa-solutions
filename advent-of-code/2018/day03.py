"""Advent of Code 2018 Day 3: No Matter How You Slice It."""

import re


def solve(text):
    claims = []
    for line in text.splitlines():
        m = re.match(r"#(\d+) @ (\d+),(\d+): (\d+)x(\d+)", line.strip())
        if m:
            claims.append(tuple(int(v) for v in m.groups()))
    counts = {}
    for _, left, top, width, height in claims:
        for y in range(top, top + height):
            for x in range(left, left + width):
                counts[(x, y)] = counts.get((x, y), 0) + 1
    part1 = sum(1 for v in counts.values() if v > 1)
    part2 = None
    for claim in claims:
        cid, left, top, width, height = claim
        if all(counts[(x, y)] == 1
               for y in range(top, top + height)
               for x in range(left, left + width)):
            part2 = cid
            break
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
