"""Advent of Code 2018 Day 4: Repose Record."""

import re
from collections import defaultdict


def parse(text):
    entries = []
    for line in text.splitlines():
        m = re.match(r"\[(\d+)-(\d+)-(\d+) (\d+):(\d+)\] (.*)", line.strip())
        if not m:
            continue
        entries.append((tuple(int(m.group(i)) for i in range(1, 6)), m.group(6)))
    entries.sort()
    return entries


def sleep_minutes(entries):
    asleep = defaultdict(lambda: defaultdict(int))
    guard = None
    fell = None
    for (_, _, _, _, minute), message in entries:
        if "begins shift" in message:
            guard = int(re.search(r"#(\d+)", message).group(1))
        elif "falls asleep" in message:
            fell = minute
        elif "wakes up" in message:
            for m in range(fell, minute):
                asleep[guard][m] += 1
    return asleep


def solve(text):
    asleep = sleep_minutes(parse(text))
    best_guard = max(asleep, key=lambda g: sum(asleep[g].values()))
    best_minute = max(asleep[best_guard], key=lambda m: asleep[best_guard][m])
    part1 = best_guard * best_minute

    overall = None
    for guard, minutes in asleep.items():
        for minute, count in minutes.items():
            if overall is None or count > overall[0]:
                overall = (count, guard, minute)
    return part1, overall[1] * overall[2]


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
