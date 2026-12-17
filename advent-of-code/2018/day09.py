"""Advent of Code 2018 Day 9: Marble Mania."""

import re


def play(players, last_marble):
    prev = [0] * (last_marble + 1)
    nxt = [0] * (last_marble + 1)
    scores = [0] * players
    current = 0
    for marble in range(1, last_marble + 1):
        if marble % 23 == 0:
            victim = current
            for _ in range(7):
                victim = prev[victim]
            scores[marble % players] += marble + victim
            nxt[prev[victim]] = nxt[victim]
            prev[nxt[victim]] = prev[victim]
            current = nxt[victim]
        else:
            a = nxt[current]
            b = nxt[a]
            nxt[a] = marble
            prev[marble] = a
            nxt[marble] = b
            prev[b] = marble
            current = marble
    return max(scores)


def solve(text):
    numbers = [int(v) for v in re.findall(r"\d+", text)]
    players, last = numbers[0], numbers[1]
    return play(players, last), play(players, last * 100)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
