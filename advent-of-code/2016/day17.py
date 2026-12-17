"""Advent of Code 2016 Day 17: Two Steps Forward."""

import hashlib
from collections import deque

MOVES = ((0, -1, "U"), (0, 1, "D"), (-1, 0, "L"), (1, 0, "R"))


def doors(passcode, path):
    h = hashlib.md5((passcode + path).encode()).hexdigest()
    return [c in "bcdef" for c in h[:4]]


def solve(text):
    passcode = text.strip()
    queue = deque([(0, 0, "")])
    shortest = None
    longest = 0
    while queue:
        x, y, path = queue.popleft()
        if (x, y) == (3, 3):
            if shortest is None:
                shortest = path
            longest = max(longest, len(path))
            continue
        for open_door, (dx, dy, ch) in zip(doors(passcode, path), MOVES):
            if not open_door:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < 4 and 0 <= ny < 4:
                queue.append((nx, ny, path + ch))
    return shortest, longest


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
