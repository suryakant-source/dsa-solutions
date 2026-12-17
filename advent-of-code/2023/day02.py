"""Advent of Code 2023, day 2."""

import sys
from pathlib import Path

LIMIT = {"red": 12, "green": 13, "blue": 14}


def parse(text):
    games = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        head, body = line.split(": ")
        gid = int(head.split()[1])
        rounds = []
        for chunk in body.split("; "):
            counts = {}
            for item in chunk.split(", "):
                num, colour = item.split()
                counts[colour] = int(num)
            rounds.append(counts)
        games.append((gid, rounds))
    return games


def part_one(games):
    total = 0
    for gid, rounds in games:
        if all(counts.get(colour, 0) <= LIMIT[colour] for counts in rounds for colour in counts):
            total += gid
    return total


def part_two(games):
    total = 0
    for gid, rounds in games:
        power = 1
        for colour in ("red", "green", "blue"):
            power *= max((counts.get(colour, 0) for counts in rounds), default=0)
        total += power
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    games = parse(text)
    print("part 1:", part_one(games))
    print("part 2:", part_two(games))


if __name__ == "__main__":
    main()
