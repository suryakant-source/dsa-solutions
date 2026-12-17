"""Advent of Code 2026, day 8."""

import sys
from pathlib import Path

BIG = 100000000000000


def parse(text):
    fields = {}
    for line in text.strip().split("\n"):
        key, value = line.split(":")
        fields[key.strip()] = value.strip()
    return fields


def extend(seed, need):
    s = seed
    step = 1
    while len(s) < need:
        s += s[step - 1 : step - 1 + step][::-1]
        step += 1
    return s


def char_at(seed, pos):
    base = len(seed)
    while pos >= base:
        low, high = 1, 2
        while base + high * (high + 1) // 2 <= pos:
            high *= 2
        while low < high:
            mid = (low + high) // 2
            if base + mid * (mid + 1) // 2 > pos:
                high = mid
            else:
                low = mid + 1
        step = low
        prev = base + (step - 1) * step // 2
        offset = pos - prev
        pos = 2 * step - 2 - offset
    return seed[pos]


def password(seed, start, length):
    return "".join(char_at(seed, start - 1 + i) for i in range(length))


def password_small(seed, start, length):
    s = extend(seed, start - 1 + length)
    return s[start - 1 : start - 1 + length]


def part_one(text):
    f = parse(text)
    return password(f["Seed"], int(f["Password start"]), int(f["Password length"]))


def part_two(text):
    f = parse(text)
    return password(f["Seed"], int(f["Password start"]) + BIG, int(f["Password length"]))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
