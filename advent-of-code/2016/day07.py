"""Advent of Code 2016 Day 7: Internet Protocol Version 7."""

import re


def has_abba(s):
    for i in range(len(s) - 3):
        a, b, c, d = s[i:i + 4]
        if a == d and b == c and a != b:
            return True
    return False


def abas(s):
    out = []
    for i in range(len(s) - 2):
        a, b, c = s[i:i + 3]
        if a == c and a != b:
            out.append(a + b + c)
    return out


def split_address(line):
    parts = re.split(r"\[|\]", line)
    outside = parts[0::2]
    inside = parts[1::2]
    return outside, inside


def supports_tls(line):
    outside, inside = split_address(line)
    if any(has_abba(chunk) for chunk in inside):
        return False
    return any(has_abba(chunk) for chunk in outside)


def supports_ssl(line):
    outside, inside = split_address(line)
    outside_abas = [aba for chunk in outside for aba in abas(chunk)]
    inside_abas = {aba for chunk in inside for aba in abas(chunk)}
    for aba in outside_abas:
        bab = aba[1] + aba[0] + aba[1]
        if bab in inside_abas:
            return True
    return False


def solve(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return sum(map(supports_tls, lines)), sum(map(supports_ssl, lines))


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
