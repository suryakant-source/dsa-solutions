#!/usr/bin/env python3
"""AoC 2021 Day 21: Dirac Dice."""
import re
import sys
from collections import defaultdict
from itertools import product


def main():
    pos = [int(v) for v in re.findall(r"(\d+)", open("input.txt").read())][1::2][:2]

    # part 1: deterministic 100-sided die
    p = list(pos)
    score = [0, 0]
    die = 0
    rolls = 0
    turn = 0
    while max(score) < 1000:
        move = 0
        for _ in range(3):
            die = die % 100 + 1
            move += die
            rolls += 1
        p[turn] = (p[turn] - 1 + move) % 10 + 1
        score[turn] += p[turn]
        turn ^= 1
    print("Part 1:", min(score) * rolls)

    # part 2: quantum die
    dist = defaultdict(int)
    for a, b, c in product((1, 2, 3), repeat=3):
        dist[a + b + c] += 1
    states = {(pos[0], 0, pos[1], 0, 0): 1}
    wins = [0, 0]
    while states:
        nxt = defaultdict(int)
        for (p1, s1, p2, s2, turn), cnt in states.items():
            for roll, ways in dist.items():
                if turn == 0:
                    np1 = (p1 - 1 + roll) % 10 + 1
                    ns1 = s1 + np1
                    if ns1 >= 21:
                        wins[0] += cnt * ways
                    else:
                        nxt[(np1, ns1, p2, s2, 1)] += cnt * ways
                else:
                    np2 = (p2 - 1 + roll) % 10 + 1
                    ns2 = s2 + np2
                    if ns2 >= 21:
                        wins[1] += cnt * ways
                    else:
                        nxt[(p1, s1, np2, ns2, 0)] += cnt * ways
        states = nxt
    print("Part 2:", max(wins))


if __name__ == "__main__":
    main()
