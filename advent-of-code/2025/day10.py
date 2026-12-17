"""Advent of Code 2025, day 10."""

import re
import sys
from collections import deque
from pathlib import Path


def parse(text):
    machines = []
    for line in text.strip().split("\n"):
        line = line.strip()
        if not line:
            continue
        diagram = re.search(r"\[([.#]+)\]", line).group(1)
        buttons = [tuple(int(v) for v in b.split(",")) for b in re.findall(r"\(([\d,]+)\)", line)]
        target = 0
        for i, ch in enumerate(diagram):
            if ch == "#":
                target |= 1 << i
        machines.append((target, buttons, len(diagram)))
    return machines


def solve(target, buttons, n):
    start = 0
    if start == target:
        return 0
    seen = {start: 0}
    queue = deque([start])
    masks = []
    for button in buttons:
        mask = 0
        for i in button:
            mask |= 1 << i
        masks.append(mask)
    while queue:
        state = queue.popleft()
        for mask in masks:
            nxt = state ^ mask
            if nxt not in seen:
                seen[nxt] = seen[state] + 1
                if nxt == target:
                    return seen[nxt]
                queue.append(nxt)
    return -1


def part_one(machines):
    return sum(solve(target, buttons, n) for target, buttons, n in machines)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(parse(text)))


if __name__ == "__main__":
    main()
