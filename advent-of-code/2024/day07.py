"""Advent of Code 2024, day 7."""

import sys
from pathlib import Path


def parse(text):
    rows = []
    for line in text.strip().split("\n"):
        if line.strip():
            target, rest = line.split(":")
            rows.append((int(target), [int(v) for v in rest.split()]))
    return rows


def possible(target, values, concat):
    states = {values[0]}
    for value in values[1:]:
        nxt = set()
        for state in states:
            if state > target:
                continue
            nxt.add(state + value)
            nxt.add(state * value)
            if concat:
                nxt.add(int(str(state) + str(value)))
        states = nxt
    return target in states


def part_one(rows):
    return sum(target for target, values in rows if possible(target, values, False))


def part_two(rows):
    return sum(target for target, values in rows if possible(target, values, True))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    rows = parse(text)
    print("part 1:", part_one(rows))
    print("part 2:", part_two(rows))


if __name__ == "__main__":
    main()
