"""Advent of Code 2023, day 6."""

import sys
from pathlib import Path


def parse(text):
    lines = [line for line in text.split("\n") if line.strip()]
    times = [int(x) for x in lines[0].split(":", 1)[1].split()]
    distances = [int(x) for x in lines[1].split(":", 1)[1].split()]
    return list(zip(times, distances))


def ways(time, record):
    total = 0
    for hold in range(time + 1):
        if hold * (time - hold) > record:
            total += 1
    return total


def part_one(races):
    product = 1
    for time, record in races:
        product *= ways(time, record)
    return product


def ways_fast(time, record):
    lo, hi = 0, time // 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * (time - mid) > record:
            hi = mid
        else:
            lo = mid + 1
    first = lo
    lo, hi = time // 2, time
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * (time - mid) > record:
            lo = mid
        else:
            hi = mid - 1
    last = lo
    if first * (time - first) <= record:
        return 0
    return last - first + 1


def part_two(text):
    lines = [line for line in text.split("\n") if line.strip()]
    time = int(lines[0].split(":", 1)[1].replace(" ", ""))
    record = int(lines[1].split(":", 1)[1].replace(" ", ""))
    return ways_fast(time, record)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    races = parse(text)
    print("part 1:", part_one(races))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
