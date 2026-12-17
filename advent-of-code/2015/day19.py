"""Advent of Code 2015 Day 19: Medicine for Rudolph."""

import random


def parse(text):
    rules = []
    molecule = ""
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if " => " in line:
            a, b = line.split(" => ")
            rules.append((a.strip(), b.strip()))
        else:
            molecule = line
    return rules, molecule


def distinct_after_one(rules, molecule):
    seen = set()
    for src, dst in rules:
        start = 0
        while True:
            i = molecule.find(src, start)
            if i == -1:
                break
            seen.add(molecule[:i] + dst + molecule[i + len(src):])
            start = i + 1
    return len(seen)


def reduce_to_e(rules, molecule, rng):
    """Work backwards from the molecule to 'e', longest replacement first."""
    atoms = {a for a, _ in rules}
    reverse = [(b, a) for a, b in rules] + [(a, "e") for a in atoms]
    if rng is not None:
        rng.shuffle(reverse)
    reverse.sort(key=lambda t: -len(t[0]))
    m = molecule
    steps = 0
    limit = 10 * len(molecule)
    while m != "e":
        for dst, src in reverse:
            i = m.find(dst)
            if i != -1:
                m = m[:i] + src + m[i + len(dst):]
                steps += 1
                break
        else:
            return None
        if steps > limit:
            return None
    return steps


def solve(text, tries=200):
    rules, molecule = parse(text)
    part1 = distinct_after_one(rules, molecule)
    part2 = reduce_to_e(rules, molecule, None)
    rng = random.Random(12345)
    attempt = 0
    while part2 is None and attempt < tries:
        part2 = reduce_to_e(rules, molecule, rng)
        attempt += 1
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
