"""Advent of Code 2016 Day 19: An Elephant Named Joseph."""

from collections import deque


def across_the_circle(n):
    left = deque(range(1, n // 2 + 1))
    right = deque(range(n // 2 + 1, n + 1))
    remaining = n
    while remaining > 1:
        current = left.popleft()
        right.popleft()
        if remaining % 2 == 1:
            left.append(right.popleft())
        right.append(current)
        remaining -= 1
    return left[0] if left else right[0]


def solve(text):
    n = int(text.strip())
    part1 = 2 * (n - 2 ** (n.bit_length() - 1)) + 1
    return part1, across_the_circle(n)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
