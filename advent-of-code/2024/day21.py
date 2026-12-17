"""Advent of Code 2024, day 21."""

import sys
from collections import deque
from functools import lru_cache
from pathlib import Path

NUMERIC = ["789", "456", "123", " 0A"]
DIRECTIONAL = [" ^A", "<v>"]


def build(pad):
    coords = {}
    for r, row in enumerate(pad):
        for c, ch in enumerate(row):
            if ch != " ":
                coords[ch] = (r, c)
    return coords


def paths(pad, coords):
    moves = {}
    keys = list(coords)
    for start in keys:
        for end in keys:
            if start == end:
                moves[(start, end)] = ["A"]
                continue
            best = None
            results = []
            queue = deque([(coords[start], "")])
            seen = {coords[start]: 0}
            while queue:
                (r, c), sofar = queue.popleft()
                if best is not None and len(sofar) > best:
                    continue
                for dr, dc, ch in ((1, 0, "v"), (-1, 0, "^"), (0, 1, ">"), (0, -1, "<")):
                    nr, nc = r + dr, c + dc
                    if not (0 <= nr < len(pad) and 0 <= nc < len(pad[0])):
                        continue
                    if pad[nr][nc] == " ":
                        continue
                    nxt = sofar + ch
                    if best is not None and len(nxt) > best:
                        continue
                    if (nr, nc) == coords[end]:
                        if best is None:
                            best = len(nxt)
                        if len(nxt) == best:
                            results.append(nxt + "A")
                        continue
                    if seen.get((nr, nc), 10**9) < len(nxt):
                        continue
                    seen[(nr, nc)] = len(nxt)
                    queue.append(((nr, nc), nxt))
            moves[(start, end)] = results
    return moves


NUM_COORDS = build(NUMERIC)
DIR_COORDS = build(DIRECTIONAL)
NUM_MOVES = paths(NUMERIC, NUM_COORDS)
DIR_MOVES = paths(DIRECTIONAL, DIR_COORDS)


def solve(code, robots):
    @lru_cache(maxsize=None)
    def cost(sequence, depth):
        if depth == 0:
            return len(sequence)
        total = 0
        previous = "A"
        for ch in sequence:
            best = min(cost(option, depth - 1) for option in DIR_MOVES[(previous, ch)])
            total += best
            previous = ch
        return total

    total = 0
    previous = "A"
    for ch in code:
        best = min(cost(option, robots - 1) for option in NUM_MOVES[(previous, ch)])
        total += best
        previous = ch
    return total


def run(text, robots):
    total = 0
    for code in text.strip().split("\n"):
        code = code.strip()
        if not code:
            continue
        value = int(code[:-1])
        total += value * solve(code, robots)
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", run(text, 3))
    print("part 2:", run(text, 26))


if __name__ == "__main__":
    main()
