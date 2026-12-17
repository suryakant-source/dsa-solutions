"""Advent of Code 2018 Day 17: Reservoir Research.

Worklist flow.  Water falls while the cell below is open and spreads sideways
only where something holds it up (clay, or water already at rest).  A row that
fills pushes exactly the cells directly above it, because those are the only
fronts whose support changed; a row that spills pushes its two open ends and
is never spilled twice.  So every cell enters the wet set once, and the work
is bounded by the size of the scan rather than by a number of sweeps.
"""

import re
import sys
import time

SPRING_X = 500
STEP_CAP = 60000000


def parse(text):
    clay = set()
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        nums = [int(v) for v in re.findall(r"\d+", line)]
        if len(nums) != 3:
            raise ValueError("cannot parse line: %r" % line)
        if line.startswith("x="):
            x, y1, y2 = nums
            for y in range(y1, y2 + 1):
                clay.add((x, y))
        else:
            y, x1, x2 = nums
            for x in range(x1, x2 + 1):
                clay.add((x, y))
    return clay


def solve(text, verbose=True):
    t0 = time.time()
    clay = parse(text)
    if not clay:
        return 0, 0
    min_x = min(x for x, _ in clay)
    max_x = max(x for x, _ in clay)
    min_y = min(y for _, y in clay)
    max_y = max(y for _, y in clay)
    if verbose:
        print("stage: parsed %d clay cells, x %d..%d, y %d..%d"
              % (len(clay), min_x, max_x, min_y, max_y), flush=True)

    wet = set()
    settled = set()
    spilled = set()
    stack = [(SPRING_X, 0)]
    steps = 0
    spans = 0

    while stack:
        x, y = stack.pop()
        steps += 1
        if steps > STEP_CAP:
            raise RuntimeError("worklist did not settle within %d steps" % steps)
        if (x, y) in clay or (x, y) in settled:
            continue
        # fall
        while y <= max_y and (x, y) not in clay and (x, y) not in settled:
            wet.add((x, y))
            steps += 1
            if (x, y + 1) in clay or (x, y + 1) in settled:
                break
            y += 1
        if y > max_y or (x, y) in clay or (x, y) in settled:
            continue
        # resting on clay or on settled water: expand this row
        left = x
        while ((left - 1, y) not in clay
               and ((left - 1, y + 1) in clay or (left - 1, y + 1) in settled)):
            left -= 1
        right = x
        while ((right + 1, y) not in clay
               and ((right + 1, y + 1) in clay or (right + 1, y + 1) in settled)):
            right += 1
        spans += 1
        for xx in range(left, right + 1):
            wet.add((xx, y))
        if (left - 1, y) in clay and (right + 1, y) in clay:
            for xx in range(left, right + 1):
                settled.add((xx, y))
            above = y - 1
            if above >= 0:
                # only fronts that already exist: a cell water is sitting in
                # whose support just changed.  Seeding the whole row above
                # would invent water where none was falling.
                for xx in range(left, right + 1):
                    if ((xx, above) in wet and (xx, above) not in clay
                            and (xx, above) not in settled):
                        stack.append((xx, above))
        else:
            if (y, left, right) in spilled:
                continue
            spilled.add((y, left, right))
            if (left - 1, y) not in clay:
                stack.append((left - 1, y))
            if (right + 1, y) not in clay:
                stack.append((right + 1, y))

    if verbose:
        print("stage: flow done in %.3fs, %d steps, %d spans, %d spills, "
              "%d settled, %d wet"
              % (time.time() - t0, steps, spans, len(spilled),
                 len(settled), len(wet)), flush=True)

    part1 = sum(1 for (x, y) in wet if min_y <= y <= max_y)
    part2 = sum(1 for (x, y) in settled if min_y <= y <= max_y)
    if verbose:
        print("stage: total %.3fs" % (time.time() - t0), flush=True)
    return part1, part2


def main():
    try:
        p1, p2 = solve(open("input.txt").read())
    except RuntimeError as exc:
        print("stage: %s" % exc, flush=True)
        raise SystemExit(1)
    print("Part 1:", p1, flush=True)
    print("Part 2:", p2, flush=True)


if __name__ == "__main__":
    main()
