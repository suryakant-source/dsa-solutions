"""Advent of Code 2023, day 1."""

import sys
from pathlib import Path


def part_one(text):
    total = 0
    for line in text.split("\n"):
        digits = [ch for ch in line if ch.isdigit()]
        if digits:
            total += int(digits[0] + digits[-1])
    return total


WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def digits_with_words(line):
    found = []
    for i, ch in enumerate(line):
        if ch.isdigit():
            found.append((i, int(ch)))
            continue
        for value, word in enumerate(WORDS, start=1):
            if line.startswith(word, i):
                found.append((i, value))
    return found


def part_two(text):
    total = 0
    for line in text.split("\n"):
        found = digits_with_words(line)
        if found:
            total += found[0][1] * 10 + found[-1][1]
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
