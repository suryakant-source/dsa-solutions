"""Advent of Code 2018 Day 2: Inventory Management System."""

from collections import Counter


def solve(text):
    ids = [line.strip() for line in text.splitlines() if line.strip()]
    twos = threes = 0
    for box in ids:
        counts = Counter(box).values()
        if 2 in counts:
            twos += 1
        if 3 in counts:
            threes += 1
    part1 = twos * threes
    part2 = None
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = ids[i], ids[j]
            if len(a) != len(b):
                continue
            diff = [k for k in range(len(a)) if a[k] != b[k]]
            if len(diff) == 1:
                part2 = "".join(a[k] for k in range(len(a)) if a[k] == b[k])
                break
        if part2:
            break
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
