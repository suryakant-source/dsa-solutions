"""Advent of Code 2023, day 4."""

import sys
from pathlib import Path


def parse(text):
    cards = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        head, body = line.split(": ")
        winning, have = body.split(" | ")
        cards.append((int(head.split()[1]), set(winning.split()), set(have.split())))
    return cards


def part_one(cards):
    total = 0
    for _, winning, have in cards:
        hits = len(winning & have)
        if hits:
            total += 1 << (hits - 1)
    return total


def part_two(cards):
    hits = [len(winning & have) for _, winning, have in cards]
    counts = [1] * len(hits)
    for i, n in enumerate(hits):
        for j in range(i + 1, min(len(hits), i + 1 + n)):
            counts[j] += counts[i]
    return sum(counts)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    cards = parse(text)
    print("part 1:", part_one(cards))
    print("part 2:", part_two(cards))


if __name__ == "__main__":
    main()
