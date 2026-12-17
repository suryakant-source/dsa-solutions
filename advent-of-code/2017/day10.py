"""Advent of Code 2017 Day 10: Knot Hash."""

import sys


def one_round(values, lengths, position=0, skip=0):
    size = len(values)
    for length in lengths:
        for i in range(length // 2):
            a = (position + i) % size
            b = (position + length - 1 - i) % size
            values[a], values[b] = values[b], values[a]
        position = (position + length + skip) % size
        skip += 1
    return position, skip


def knot_hash(text):
    lengths = [ord(c) for c in text] + [17, 31, 73, 47, 23]
    values = list(range(256))
    position = skip = 0
    for _ in range(64):
        position, skip = one_round(values, lengths, position, skip)
    dense = []
    for i in range(0, 256, 16):
        x = 0
        for v in values[i:i + 16]:
            x ^= v
        dense.append(x)
    return "".join("%02x" % d for d in dense)


def solve(text, size=256):
    raw = text.strip()
    try:
        lengths = [int(v) for v in raw.split(",")]
        values = list(range(size))
        one_round(values, lengths)
        part1 = values[0] * values[1]
    except ValueError:
        part1 = None
    return part1, knot_hash(raw)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
