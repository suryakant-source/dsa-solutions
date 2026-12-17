"""Advent of Code 2016 Day 11: Radioisotope Thermoelectric Generators.

State is stored as (elevator, sorted tuple of per-element (generator floor,
microchip floor) nibbles).  Because the two kinds of object are interchangeable
within a kind, sorting those nibbles gives a canonical form for free, which is
what keeps the search from exploding on the symmetry of identical pairs.
"""

import re
from collections import deque


def parse(text):
    floors = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        floors.append(line)
    while len(floors) < 4:
        floors.append("")
    elements = []
    seen = {}
    for floor, line in enumerate(floors):
        for m in re.finditer(r"a (\w+)(-compatible)? (generator|microchip)", line):
            name = m.group(1)
            kind = 0 if m.group(3) == "generator" else 1
            if name not in seen:
                seen[name] = len(elements)
                elements.append([None, None])
            elements[seen[name]][kind] = floor
    return [tuple(e) for e in elements]


def floor_safe(items, floor):
    gens = 0
    chips = 0
    for i, (gf, cf) in enumerate(items):
        if gf == floor:
            gens |= 1 << i
        if cf == floor:
            chips |= 1 << i
    return gens == 0 or (chips & ~gens) == 0


def fewest_steps(elements):
    n = len(elements)
    goal = tuple([(3, 3)] * n)
    start = tuple(sorted(elements))
    seen = {(0, start)}
    queue = deque([(0, start, 0)])
    while queue:
        elevator, state, dist = queue.popleft()
        if state == goal:
            return dist
        present = []
        for i, (gf, cf) in enumerate(state):
            if gf == elevator:
                present.append((i, 0))
            if cf == elevator:
                present.append((i, 1))
        count = len(present)
        for target in (elevator - 1, elevator + 1):
            if not 0 <= target < 4:
                continue
            for a in range(count):
                for b in range(a, count):
                    picks = (present[a],) if a == b else (present[a], present[b])
                    moved = list(state)
                    for index, kind in picks:
                        floors = list(moved[index])
                        floors[kind] = target
                        moved[index] = tuple(floors)
                    if not (floor_safe(moved, elevator) and floor_safe(moved, target)):
                        continue
                    new_state = tuple(sorted(moved))
                    key = (target, new_state)
                    if key in seen:
                        continue
                    seen.add(key)
                    queue.append((target, new_state, dist + 1))
    return None


def solve(text, extra_pairs=0):
    elements = parse(text)
    part1 = fewest_steps(elements)
    if extra_pairs:
        more = list(elements) + [(0, 0)] * extra_pairs
        part2 = fewest_steps(more)
    else:
        part2 = None
    return part1, part2


def main():
    text = open("input.txt").read()
    print("Part 1:", solve(text, 0)[0])
    print("Part 2:", solve(text, 2)[1])


if __name__ == "__main__":
    main()
