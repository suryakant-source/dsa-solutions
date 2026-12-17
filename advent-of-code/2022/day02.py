#!/usr/bin/env python3
"""AoC 2022 Day 2: Rock Paper Scissors."""
import sys


def main():
    lines = [l.split() for l in open("input.txt").read().splitlines() if l.strip()]
    p1 = 0
    p2 = 0
    for a, b in lines:
        opp = "ABC".index(a)          # 0 rock, 1 paper, 2 scissors
        me = "XYZ".index(b)           # part 1: 0 rock, 1 paper, 2 scissors
        p1 += me + 1
        if me == opp:
            p1 += 3
        elif (me - opp) % 3 == 1:
            p1 += 6
        # part 2: X lose, Y draw, Z win
        want = "XYZ".index(b)         # 0 lose, 1 draw, 2 win
        if want == 1:
            mine = opp
            p2 += mine + 1 + 3
        elif want == 2:
            mine = (opp + 1) % 3
            p2 += mine + 1 + 6
        else:
            mine = (opp + 2) % 3
            p2 += mine + 1
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
