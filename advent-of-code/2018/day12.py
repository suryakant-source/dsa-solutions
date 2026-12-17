"""Advent of Code 2018 Day 12: Subterranean Sustainability.

Plants are tracked as a set of pot numbers.  The cycle detection keys on the
*shape* of the row (pot offsets relative to the leftmost plant), because the
row keeps sliding right forever: the absolute positions never repeat, but the
shape does, and once it repeats the total grows by a fixed amount per cycle.
"""

import re


def parse(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    initial = re.search(r"initial state: ([#.]+)", lines[0]).group(1)
    rules = {}
    for line in lines[1:]:
        m = re.match(r"([#.]{5}) => ([#.])", line)
        if m:
            rules[m.group(1)] = m.group(2)
    return initial, rules


def generation(plants, rules):
    if not plants:
        return set()
    new = set()
    for pot in range(min(plants) - 2, max(plants) + 3):
        pattern = "".join("#" if pot + d in plants else "." for d in (-2, -1, 0, 1, 2))
        if rules.get(pattern, ".") == "#":
            new.add(pot)
    return new


def shape(plants):
    if not plants:
        return ()
    left = min(plants)
    return tuple(sorted(p - left for p in plants))


def solve(text, generations=20, big=50000000000):
    initial, rules = parse(text)
    plants = {i for i, ch in enumerate(initial) if ch == "#"}

    for _ in range(generations):
        plants = generation(plants, rules)
    part1 = sum(plants)

    plants = {i for i, ch in enumerate(initial) if ch == "#"}
    seen = {}
    step = 0
    while step < big:
        key = shape(plants)
        if key in seen:
            last_step, last_total, last_left = seen[key]
            period = step - last_step
            jump = (big - step) // period
            if jump:
                shift = jump * (min(plants) - last_left)
                plants = {p + shift for p in plants}
                step += jump * period
                continue
        seen[key] = (step, sum(plants), min(plants) if plants else 0)
        plants = generation(plants, rules)
        step += 1
    return part1, sum(plants)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
