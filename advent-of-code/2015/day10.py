"""Advent of Code 2015 Day 10: Elves Look, Elves Say."""


def step(s):
    out = []
    i = 0
    n = len(s)
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        out.append(str(j - i))
        out.append(s[i])
        i = j
    return "".join(out)


def solve(text, iters1=40, iters2=50):
    s = text.strip()
    for _ in range(iters1):
        s = step(s)
    part1 = len(s)
    for _ in range(iters2 - iters1):
        s = step(s)
    return part1, len(s)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
