"""Advent of Code 2015 Day 9: All in a Single Night."""

import itertools


def solve(text):
    dist = {}
    cities = set()
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        a, _, b, _, d = line.split()
        d = int(d)
        dist[(a, b)] = dist[(b, a)] = d
        cities.add(a)
        cities.add(b)
    cities = sorted(cities)
    shortest = None
    longest = None
    for perm in itertools.permutations(cities):
        total = sum(dist[(perm[i], perm[i + 1])] for i in range(len(perm) - 1))
        if shortest is None or total < shortest:
            shortest = total
        if longest is None or total > longest:
            longest = total
    return shortest, longest


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
