"""Advent of Code 2016 Day 18: Like a Rogue."""


def safe_tiles(first, rows):
    width = len(first)
    mask = (1 << width) - 1
    row = 0
    for i, ch in enumerate(first):
        if ch == "^":
            row |= 1 << i
    total = width - bin(row).count("1")
    for _ in range(rows - 1):
        row = ((row << 1) ^ (row >> 1)) & mask
        total += width - bin(row).count("1")
    return total


def solve(text, rows=(40, 400000)):
    first = text.strip()
    return safe_tiles(first, rows[0]), safe_tiles(first, rows[1])


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
