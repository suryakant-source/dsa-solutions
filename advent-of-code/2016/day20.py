"""Advent of Code 2016 Day 20: Firewall Rules."""

LIMIT = 4294967296


def solve(text, limit=LIMIT):
    ranges = sorted(tuple(int(v) for v in line.split("-"))
                    for line in text.splitlines() if line.strip())
    part1 = None
    allowed = 0
    current = 0
    for low, high in ranges:
        if low > current:
            if part1 is None:
                part1 = current
            allowed += low - current
        current = max(current, high + 1)
    if current < limit:
        if part1 is None:
            part1 = current
        allowed += limit - current
    return part1, allowed


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
