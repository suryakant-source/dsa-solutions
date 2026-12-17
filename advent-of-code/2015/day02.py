"""Advent of Code 2015 Day 2: I Was Told There Would Be No Math."""


def solve(text):
    paper = 0
    ribbon = 0
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        l, w, h = sorted(int(x) for x in line.split("x"))
        paper += 2 * (l * w + w * h + h * l) + l * w
        ribbon += 2 * (l + w) + l * w * h
    return paper, ribbon


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
