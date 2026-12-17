#!/usr/bin/env python3
"""AoC 2020 Day 4: Passport Processing."""
import re
import sys

REQ = ["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"]


def valid(f):
    try:
        if not re.fullmatch(r"\d{4}", f["byr"]) or not 1920 <= int(f["byr"]) <= 2002:
            return False
        if not re.fullmatch(r"\d{4}", f["iyr"]) or not 2010 <= int(f["iyr"]) <= 2020:
            return False
        if not re.fullmatch(r"\d{4}", f["eyr"]) or not 2020 <= int(f["eyr"]) <= 2030:
            return False
        m = re.fullmatch(r"(\d+)(cm|in)", f["hgt"])
        if not m:
            return False
        n, unit = int(m.group(1)), m.group(2)
        if unit == "cm" and not 150 <= n <= 193:
            return False
        if unit == "in" and not 59 <= n <= 76:
            return False
        if not re.fullmatch(r"#[0-9a-f]{6}", f["hcl"]):
            return False
        if f["ecl"] not in ("amb", "blu", "brn", "gry", "grn", "hzl", "oth"):
            return False
        if not re.fullmatch(r"\d{9}", f["pid"]):
            return False
    except KeyError:
        return False
    return True


def main():
    blocks = open("input.txt").read().split("\n\n")
    passports = []
    for b in blocks:
        f = dict(re.findall(r"([a-z]{3}):(\S+)", b))
        if f:
            passports.append(f)
    print("Part 1:", sum(1 for f in passports if all(k in f for k in REQ)))
    print("Part 2:", sum(1 for f in passports if all(k in f for k in REQ) and valid(f)))


if __name__ == "__main__":
    main()
