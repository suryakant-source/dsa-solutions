"""Advent of Code 2015 Day 17: No Such Thing as Too Much."""

from itertools import combinations


def solve(text, target=150):
    sizes = [int(x) for x in text.split()]
    total = 0
    fewest = None
    ways_with_fewest = 0
    for k in range(1, len(sizes) + 1):
        count = 0
        for combo in combinations(sizes, k):
            if sum(combo) == target:
                count += 1
        total += count
        if count and fewest is None:
            fewest = k
            ways_with_fewest = count
    return total, ways_with_fewest


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
