"""Advent of Code 2017 Day 17: Spinlock."""


def solve(text, insertions=2017, insertions2=50000000):
    steps = int(text.strip())
    buffer = [0]
    position = 0
    for value in range(1, insertions + 1):
        position = (position + steps) % len(buffer) + 1
        buffer.insert(position, value)
    part1 = buffer[(buffer.index(insertions) + 1) % len(buffer)]

    position = 0
    after_zero = None
    for value in range(1, insertions2 + 1):
        position = (position + steps) % value + 1
        if position == 1:
            after_zero = value
    return part1, after_zero


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
