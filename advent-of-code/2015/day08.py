"""Advent of Code 2015 Day 8: Matchsticks."""


def memory_length(s):
    inner = s[1:-1]
    i = 0
    n = 0
    while i < len(inner):
        if inner[i] == "\\":
            if inner[i + 1] == "x":
                i += 4
            else:
                i += 2
        else:
            i += 1
        n += 1
    return n


def encoded_length(s):
    n = 2
    for ch in s:
        n += 2 if ch in ('"', "\\") else 1
    return n


def solve(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    code = sum(len(s) for s in lines)
    mem = sum(memory_length(s) for s in lines)
    enc = sum(encoded_length(s) for s in lines)
    return code - mem, enc - code


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
