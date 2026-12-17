"""Advent of Code 2016 Day 21: Scrambled Letters and Hash."""

import re
from itertools import permutations


def rotate_right(s, n):
    n %= len(s)
    return s[-n:] + s[:-n] if n else s


def apply(password, line):
    nums = [int(v) for v in re.findall(r"\d+", line)]
    if line.startswith("swap position"):
        x, y = nums
        chars = list(password)
        chars[x], chars[y] = chars[y], chars[x]
        return "".join(chars)
    if line.startswith("swap letter"):
        x, y = re.findall(r"letter (\w)", line)
        chars = list(password)
        i, j = chars.index(x), chars.index(y)
        chars[i], chars[j] = chars[j], chars[i]
        return "".join(chars)
    if line.startswith("rotate left"):
        n = nums[0] % len(password)
        return password[n:] + password[:n]
    if line.startswith("rotate right"):
        return rotate_right(password, nums[0])
    if line.startswith("rotate based"):
        letter = re.search(r"letter (\w)", line).group(1)
        index = password.index(letter)
        return rotate_right(password, 1 + index + (1 if index >= 4 else 0))
    if line.startswith("reverse"):
        x, y = nums
        return password[:x] + password[x:y + 1][::-1] + password[y + 1:]
    if line.startswith("move position"):
        x, y = nums
        chars = list(password)
        ch = chars.pop(x)
        chars.insert(y, ch)
        return "".join(chars)
    raise ValueError("unknown instruction: %s" % line)


def scramble(password, instructions):
    for line in instructions:
        password = apply(password, line)
    return password


def solve(text, start="abcdefgh", target="fbgdceah"):
    instructions = [line.strip() for line in text.splitlines() if line.strip()]
    part1 = scramble(start, instructions)
    part2 = None
    for candidate in permutations(sorted(start)):
        candidate = "".join(candidate)
        if scramble(candidate, instructions) == target:
            part2 = candidate
            break
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
