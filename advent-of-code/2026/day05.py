"""Advent of Code 2026, day 5."""

import sys
from pathlib import Path


def press(value, button):
    inner = button[1:-1]
    if inner == "oct":
        return int(oct(value)[2:])
    if inner == "bksp":
        return value // 10
    if inner.startswith("*"):
        return value * int(inner[1:])
    if inner.startswith("/"):
        return value // int(inner[1:])
    if "->" in inner:
        old, new = inner.split("->")
        return int(str(value).replace(old, new))
    if value == 0:
        return int(inner)
    return int(str(value) + inner)


def reachable(buttons, presses=3):
    seen = {0}
    frontier = {0}
    for _ in range(presses):
        nxt = set()
        for value in frontier:
            for button in buttons:
                nxt.add(press(value, button))
        seen |= nxt
        frontier = nxt
    return seen


def part_one(buttons):
    return sum(reachable(buttons))


def part_two(buttons):
    seen = {0}
    frontier = [0]
    while frontier:
        nxt = []
        for value in frontier:
            for button in buttons:
                new = press(value, button)
                if new <= 9999 and new not in seen:
                    seen.add(new)
                    nxt.append(new)
        frontier = nxt
    return sum(seen)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    buttons = text.split()
    print("part 1:", part_one(buttons))
    print("part 2:", part_two(buttons))


if __name__ == "__main__":
    main()
