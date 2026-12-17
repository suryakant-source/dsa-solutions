"""Advent of Code 2015 Day 11: Corporate Policy."""


def valid(p):
    if any(c in p for c in "iol"):
        return False
    if not any(ord(p[i + 1]) == ord(p[i]) + 1 and ord(p[i + 2]) == ord(p[i]) + 2
               for i in range(len(p) - 2)):
        return False
    pairs = 0
    i = 0
    while i < len(p) - 1:
        if p[i] == p[i + 1]:
            pairs += 1
            i += 2
        else:
            i += 1
    return pairs >= 2


def nxt(p):
    chars = list(p)
    i = len(chars) - 1
    while i >= 0:
        if chars[i] == "z":
            chars[i] = "a"
            i -= 1
        else:
            chars[i] = chr(ord(chars[i]) + 1)
            break
    return "".join(chars)


def solve(text):
    p = text.strip()
    while not valid(p):
        p = nxt(p)
    part1 = p
    p = nxt(p)
    while not valid(p):
        p = nxt(p)
    return part1, p


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
