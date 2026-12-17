#!/usr/bin/env python3
"""AoC 2022 Day 6: Tuning Trouble."""
import sys


def marker(s, n):
    for i in range(len(s) - n + 1):
        if len(set(s[i:i + n])) == n:
            return i + n
    return None


def main():
    data = open("input.txt").read().strip()
    print("Part 1:", marker(data, 4))
    print("Part 2:", marker(data, 14))


if __name__ == "__main__":
    main()
