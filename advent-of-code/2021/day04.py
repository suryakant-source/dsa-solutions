#!/usr/bin/env python3
"""AoC 2021 Day 4: Giant Squid."""
import sys


def main():
    blocks = open("input.txt").read().split("\n\n")
    draws = [int(x) for x in blocks[0].replace("\n", ",").split(",") if x.strip()]
    boards = []
    for b in blocks[1:]:
        rows = [[int(x) for x in line.split()] for line in b.splitlines() if line.strip()]
        if rows:
            boards.append(rows)

    def wins(board, called):
        for r in range(5):
            if all(board[r][c] in called for c in range(5)):
                return True
        for c in range(5):
            if all(board[r][c] in called for r in range(5)):
                return True
        return False

    called = set()
    first = last = None
    remaining = list(range(len(boards)))
    for n in draws:
        called.add(n)
        for i in list(remaining):
            if wins(boards[i], called):
                score = sum(v for row in boards[i] for v in row if v not in called) * n
                if first is None:
                    first = score
                last = score
                remaining.remove(i)
        if not remaining:
            break
    print("Part 1:", first)
    print("Part 2:", last)


if __name__ == "__main__":
    main()
