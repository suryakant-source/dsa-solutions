"""Advent of Code 2018 Day 23: Experimental Emergency Teleportation.

Part 1 is complete.  Part 2 is not implemented: the maximum-overlap point in
the transformed 4D space needs an algorithm I have not written correctly yet,
and the earlier version (four nested loops over candidate coordinates) never
finished, which is why a run used to print nothing at all.  Every stage is
printed and flushed so a silent run cannot happen again.
"""

import re
import sys


def parse(text):
    bots = []
    for line in text.splitlines():
        nums = [int(v) for v in re.findall(r"-?\d+", line)]
        if len(nums) == 4:
            bots.append(tuple(nums))
    return bots


def solve(text):
    bots = parse(text)
    if not bots:
        return None, None
    strongest = max(bots, key=lambda b: b[3])
    sx, sy, sz, sr = strongest
    part1 = sum(1 for x, y, z, r in bots
                if abs(x - sx) + abs(y - sy) + abs(z - sz) <= sr)
    print("stage: part 1 done (%d nanobots in range of the strongest)" % part1, flush=True)
    print("stage: part 2 skipped - the max-overlap search is not implemented, "
          "so nothing is printed for part 2", flush=True)
    return part1, None


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1, flush=True)
    print("Part 2:", p2 if p2 is not None else "not implemented", flush=True)


if __name__ == "__main__":
    main()
