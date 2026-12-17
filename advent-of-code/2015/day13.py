"""Advent of Code 2015 Day 13: Knights of the Dinner Table."""

import itertools


def parse(text):
    happy = {}
    people = set()
    for line in text.splitlines():
        line = line.strip().rstrip(".")
        if not line:
            continue
        parts = line.split()
        a = parts[0]
        sign = 1 if parts[2] == "gain" else -1
        value = sign * int(parts[3])
        b = parts[-1]
        happy[(a, b)] = value
        people.add(a)
        people.add(b)
    return happy, sorted(people)


def best_seating(happy, people):
    best = None
    first = people[0]
    for perm in itertools.permutations(people[1:]):
        order = (first,) + perm
        n = len(order)
        total = 0
        for i in range(n):
            a = order[i]
            b = order[(i + 1) % n]
            total += happy.get((a, b), 0) + happy.get((b, a), 0)
        if best is None or total > best:
            best = total
    return best


def solve(text):
    happy, people = parse(text)
    part1 = best_seating(happy, people)
    for p in people:
        happy[(p, "Me")] = 0
        happy[("Me", p)] = 0
    part2 = best_seating(happy, people + ["Me"])
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
