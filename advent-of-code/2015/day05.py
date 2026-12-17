"""Advent of Code 2015 Day 5: Doesn't He Have Intern-Elves For This?"""

import re


def is_nice_part1(s):
    vowels = sum(1 for c in s if c in "aeiou")
    if vowels < 3:
        return False
    if not any(s[i] == s[i + 1] for i in range(len(s) - 1)):
        return False
    return not any(bad in s for bad in ("ab", "cd", "pq", "xy"))


def is_nice_part2(s):
    # a pair of two letters that appears at least twice without overlapping
    pair = any(s[i:i + 2] in s[i + 2:] for i in range(len(s) - 1))
    # a letter which repeats with exactly one letter between them
    between = any(s[i] == s[i + 2] for i in range(len(s) - 2))
    return pair and between


def solve(text):
    strings = [line.strip() for line in text.splitlines() if line.strip()]
    return sum(map(is_nice_part1, strings)), sum(map(is_nice_part2, strings))


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
