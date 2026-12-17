"""Advent of Code 2024, day 5."""

import sys
from pathlib import Path


def parse(text):
    head, tail = text.strip().split("\n\n")
    rules = []
    for line in head.strip().split("\n"):
        if line.strip():
            a, b = line.split("|")
            rules.append((int(a), int(b)))
    updates = []
    for line in tail.strip().split("\n"):
        if line.strip():
            updates.append([int(v) for v in line.split(",")])
    return rules, updates


def ordered(update, rules):
    pos = {page: i for i, page in enumerate(update)}
    for a, b in rules:
        if a in pos and b in pos and pos[a] > pos[b]:
            return False
    return True


def part_one(rules, updates):
    return sum(update[len(update) // 2] for update in updates if ordered(update, rules))


def part_two(rules, updates):
    total = 0
    for update in updates:
        if ordered(update, rules):
            continue
        pages = set(update)
        relevant = [(a, b) for a, b in rules if a in pages and b in pages]
        values = list(update)
        for _ in range(len(values)):
            for a, b in relevant:
                i, j = values.index(a), values.index(b)
                if i > j:
                    values[i], values[j] = values[j], values[i]
        total += values[len(values) // 2]
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    rules, updates = parse(text)
    print("part 1:", part_one(rules, updates))
    print("part 2:", part_two(rules, updates))


if __name__ == "__main__":
    main()
