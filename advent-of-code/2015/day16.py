"""Advent of Code 2015 Day 16: Aunt Sue."""

import re

TICKER = {
    "children": 3, "cats": 7, "samoyeds": 2, "pomeranians": 3, "akitas": 0,
    "vizslas": 0, "goldfish": 5, "trees": 3, "cars": 2, "perfumes": 1,
}


def parse(text):
    sues = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"Sue (\d+):\s*(.*)", line)
        number = int(m.group(1))
        facts = {}
        for item in m.group(2).split(","):
            k, v = item.split(":")
            facts[k.strip()] = int(v)
        sues[number] = facts
    return sues


def matches_part1(facts):
    return all(TICKER[k] == v for k, v in facts.items())


def matches_part2(facts):
    for k, v in facts.items():
        t = TICKER[k]
        if k in ("cats", "trees"):
            if not v > t:
                return False
        elif k in ("pomeranians", "goldfish"):
            if not v < t:
                return False
        elif v != t:
            return False
    return True


def solve(text):
    sues = parse(text)
    part1 = [n for n, f in sues.items() if matches_part1(f)]
    part2 = [n for n, f in sues.items() if matches_part2(f)]
    return (part1[0] if part1 else None), (part2[0] if part2 else None)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
