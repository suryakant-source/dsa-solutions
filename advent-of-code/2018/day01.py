"""Advent of Code 2018 Day 1: Chronal Calibration."""


def solve(text):
    changes = [int(line) for line in text.split() if line.strip()]
    part1 = sum(changes)
    seen = {0}
    frequency = 0
    index = 0
    while True:
        frequency += changes[index % len(changes)]
        if frequency in seen:
            return part1, frequency
        seen.add(frequency)
        index += 1


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
