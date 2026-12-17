"""Advent of Code 2023, day 5."""

import sys
from pathlib import Path


def parse(text):
    blocks = [b for b in text.strip().split("\n\n") if b.strip()]
    seeds = [int(x) for x in blocks[0].split(":", 1)[1].split()]
    maps = []
    for block in blocks[1:]:
        lines = block.strip().split("\n")[1:]
        ranges = []
        for line in lines:
            if line.strip():
                dest, src, length = (int(x) for x in line.split())
                ranges.append((dest, src, length))
        maps.append(ranges)
    return seeds, maps


def convert(value, ranges):
    for dest, src, length in ranges:
        if src <= value < src + length:
            return dest + (value - src)
    return value


def part_one(seeds, maps):
    best = None
    for seed in seeds:
        value = seed
        for ranges in maps:
            value = convert(value, ranges)
        if best is None or value < best:
            best = value
    return best


def transform(ranges, table):
    out = []
    for start, length in ranges:
        pending = [(start, start + length)]
        for dest, src, size in table:
            rest = []
            for a, b in pending:
                lo, hi = max(a, src), min(b, src + size)
                if lo < hi:
                    out.append((dest + (lo - src), hi - lo))
                    if a < lo:
                        rest.append((a, lo))
                    if hi < b:
                        rest.append((hi, b))
                else:
                    rest.append((a, b))
            pending = rest
        out.extend((a, b - a) for a, b in pending)
    return out


def part_two(seeds, maps):
    ranges = [(seeds[i], seeds[i + 1]) for i in range(0, len(seeds), 2)]
    for table in maps:
        ranges = transform(ranges, table)
    return min(start for start, _ in ranges)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    seeds, maps = parse(text)
    print("part 1:", part_one(seeds, maps))
    print("part 2:", part_two(seeds, maps))


if __name__ == "__main__":
    main()
