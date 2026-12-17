"""Advent of Code 2016 Day 4: Security Through Obscurity."""

import re
from collections import Counter


def parse(text):
    rooms = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"([a-z-]+)-(\d+)\[([a-z]+)\]", line)
        rooms.append((m.group(1), int(m.group(2)), m.group(3)))
    return rooms


def is_real(name, checksum):
    counts = Counter(c for c in name if c != "-")
    order = sorted(counts, key=lambda c: (-counts[c], c))
    return "".join(order[:5]) == checksum


def decrypt(name, sector):
    out = []
    for ch in name:
        if ch == "-":
            out.append(" ")
        else:
            out.append(chr((ord(ch) - 97 + sector) % 26 + 97))
    return "".join(out)


def solve(text):
    rooms = parse(text)
    real = [(n, s) for n, s, c in rooms if is_real(n, c)]
    part1 = sum(s for _, s in real)
    part2 = None
    for name, sector in real:
        if decrypt(name, sector) == "northpole object storage":
            part2 = sector
            break
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
