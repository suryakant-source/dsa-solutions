"""Advent of Code 2016 Day 5: How About a Nice Game of Chess?"""

import hashlib


def solve(text):
    door = text.strip()
    simple = []
    positional = [None] * 8
    filled = 0
    index = 0
    while len(simple) < 8 or filled < 8:
        h = hashlib.md5((door + str(index)).encode()).hexdigest()
        if h.startswith("00000"):
            if len(simple) < 8:
                simple.append(h[5])
            pos = int(h[5], 16)
            if pos < 8 and positional[pos] is None:
                positional[pos] = h[6]
                filled += 1
        index += 1
    return "".join(simple), "".join(positional)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
