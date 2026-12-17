"""Advent of Code 2017 Day 1: Inverse Captcha."""


def solve(text):
    digits = text.strip()
    n = len(digits)
    part1 = sum(int(digits[i]) for i in range(n) if digits[i] == digits[(i + 1) % n])
    half = n // 2
    part2 = sum(int(digits[i]) for i in range(n) if digits[i] == digits[(i + half) % n])
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
