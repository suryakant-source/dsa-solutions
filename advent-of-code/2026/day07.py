"""Advent of Code 2026, day 7."""

import sys
from pathlib import Path


def parse(text):
    known = {}
    rel = []
    mid = []
    for line in text.strip().split("\n"):
        parts = line.split()
        if "between" in parts:
            mid.append((parts[0], parts[3], parts[5]))
        elif parts[2] == "at":
            x, y = parts[3].split(",")
            known[parts[0]] = (int(x), int(y))
        else:
            dx, dy = parts[2].split(",")
            rel.append((parts[0], int(dx), int(dy), parts[4]))
    return known, rel, mid


def resolve(text):
    known, rel, mid = parse(text)
    changed = True
    while changed:
        changed = False
        for name, dx, dy, base in rel:
            if name not in known and base in known:
                bx, by = known[base]
                known[name] = (bx + dx, by + dy)
                changed = True
            elif name in known and base not in known:
                x, y = known[name]
                known[base] = (x - dx, y - dy)
                changed = True
        for name, a, b in mid:
            if name in known:
                if a in known and b not in known:
                    mx, my = known[name]
                    ax, ay = known[a]
                    known[b] = (2 * mx - ax, 2 * my - ay)
                    changed = True
                elif b in known and a not in known:
                    mx, my = known[name]
                    bx, by = known[b]
                    known[a] = (2 * mx - bx, 2 * my - by)
                    changed = True
                continue
            if a in known and b in known:
                ax, ay = known[a]
                bx, by = known[b]
                known[name] = ((ax + bx) // 2, (ay + by) // 2)
                changed = True
    return known


def part_one(text):
    return resolve(text)["SHOVEL"]


def part_two(text):
    return resolve(text)["X"]


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
