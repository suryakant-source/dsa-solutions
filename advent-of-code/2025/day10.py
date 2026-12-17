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


def parse_joltage(text):
    machines = []
    for line in text.strip().split("\n"):
        line = line.strip()
        if not line:
            continue
        buttons = [tuple(int(v) for v in b.split(",")) for b in re.findall(r"\(([\d,]+)\)", line)]
        target = tuple(int(v) for v in re.search(r"\{([\d,]+)\}", line).group(1).split(","))
        machines.append((buttons, target))
    return machines


def min_presses(buttons, target):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp

    n = len(buttons)
    m = len(target)
    a = np.zeros((m, n))
    for j, button in enumerate(buttons):
        for i in button:
            a[i][j] = 1
    c = np.ones(n)
    res = milp(
        c,
        integrality=np.ones(n),
        bounds=Bounds(0, np.inf),
        constraints=LinearConstraint(a, np.array(target), np.array(target)),
    )
    if not res.success:
        raise RuntimeError("milp failed: %s" % res.message)
    return int(round(res.fun))


def part_two(text):
    return sum(min_presses(buttons, target) for buttons, target in parse_joltage(text))


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(parse(text)))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
