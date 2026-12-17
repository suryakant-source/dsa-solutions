"""Advent of Code 2023, day 7."""

import sys
from collections import Counter
from pathlib import Path

ORDER = "23456789TJQKA"


def parse(text):
    hands = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        cards, bid = line.split()
        hands.append((cards, int(bid)))
    return hands


def kind(cards):
    counts = sorted(Counter(cards).values(), reverse=True)
    if counts[0] == 5:
        return 6
    if counts[0] == 4:
        return 5
    if counts[0] == 3 and counts[1] == 2:
        return 4
    if counts[0] == 3:
        return 3
    if counts[0] == 2 and counts[1] == 2:
        return 2
    if counts[0] == 2:
        return 1
    return 0


JOKER_ORDER = "J23456789TQKA"


def kind_with_jokers(cards):
    jokers = cards.count("J")
    counts = Counter(ch for ch in cards if ch != "J")
    if not counts:
        return 6
    best = max(counts.values()) + jokers
    sizes = sorted(counts.values(), reverse=True)
    sizes[0] = best
    sizes = sorted(sizes, reverse=True)
    if sizes[0] == 5:
        return 6
    if sizes[0] == 4:
        return 5
    if sizes[0] == 3 and len(sizes) > 1 and sizes[1] == 2:
        return 4
    if sizes[0] == 3:
        return 3
    if sizes[0] == 2 and len(sizes) > 1 and sizes[1] == 2:
        return 2
    if sizes[0] == 2:
        return 1
    return 0


def strength_jokers(cards):
    return (kind_with_jokers(cards), [JOKER_ORDER.index(ch) for ch in cards])


def part_two(hands):
    ranked = sorted(hands, key=lambda hand: strength_jokers(hand[0]))
    return sum(bid * (rank + 1) for rank, (cards, bid) in enumerate(ranked))


def strength(cards):
    return (kind(cards), [ORDER.index(ch) for ch in cards])


def part_one(hands):
    ranked = sorted(hands, key=lambda hand: strength(hand[0]))
    return sum(bid * (rank + 1) for rank, (cards, bid) in enumerate(ranked))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    hands = parse(text)
    print("part 1:", part_one(hands))
    print("part 2:", part_two(hands))


if __name__ == "__main__":
    main()
