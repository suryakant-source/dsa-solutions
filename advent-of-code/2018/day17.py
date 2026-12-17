"""Advent of Code 2018 Day 17: Reservoir Research."""

import re
import sys

sys.setrecursionlimit(100000)


def solve(text):
    clay = set()
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        nums = [int(v) for v in re.findall(r"\d+", line)]
        if line.startswith("x="):
            x, y1, y2 = nums
            for y in range(y1, y2 + 1):
                clay.add((x, y))
        else:
            y, x1, x2 = nums
            for x in range(x1, x2 + 1):
                clay.add((x, y))
    min_y = min(y for _, y in clay)
    max_y = max(y for _, y in clay)
    print("stage: parsed %d clay cells, y from %d to %d" % (len(clay), min_y, max_y), flush=True)
    settled = set()
    flowing = set()
    expanded = set()

    def supported(x, y):
        return (x, y + 1) in clay or (x, y + 1) in settled

    def flow(x, y):
        if (x, y) in expanded:
            return
        expanded.add((x, y))
        # fall until something stops the water
        while y <= max_y and (x, y) not in clay and (x, y) not in settled:
            flowing.add((x, y))
            y += 1
        if y > max_y:
            return
        y -= 1
        while True:
            left = x
            while (left - 1, y) not in clay and supported(left - 1, y):
                left -= 1
            right = x
            while (right + 1, y) not in clay and supported(right + 1, y):
                right += 1
            for xx in range(left, right + 1):
                flowing.add((xx, y))
            if (left - 1, y) in clay and (right + 1, y) in clay:
                for xx in range(left, right + 1):
                    settled.add((xx, y))
                    flowing.discard((xx, y))
                y -= 1
                if y < min_y or (x, y) in clay:
                    return
                if not left <= x <= right:
                    x = left
            else:
                if (left - 1, y) not in clay:
                    flow(left - 1, y)
                if (right + 1, y) not in clay:
                    flow(right + 1, y)
                return

    flow(500, 0)
    print("stage: flow finished, %d settled, %d flowing" % (len(settled), len(flowing)), flush=True)
    in_range = lambda p: min_y <= p[1] <= max_y
    part1 = sum(1 for p in settled if in_range(p))
    part2 = sum(1 for p in (settled | flowing) if in_range(p))
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
