"""Advent of Code 2024, day 9."""

import sys
from pathlib import Path


def parse(text):
    return [int(ch) for ch in text.strip() if ch.isdigit()]


def part_one(digits):
    disk = []
    for i, length in enumerate(digits):
        if i % 2 == 0:
            disk.extend([i // 2] * length)
        else:
            disk.extend([None] * length)
    left, right = 0, len(disk) - 1
    while left < right:
        while left < right and disk[left] is not None:
            left += 1
        while left < right and disk[right] is None:
            right -= 1
        if left < right:
            disk[left], disk[right] = disk[right], disk[left]
    return sum(i * v for i, v in enumerate(disk) if v is not None)


def part_two(digits):
    files = []
    gaps = []
    pos = 0
    for i, length in enumerate(digits):
        if i % 2 == 0:
            files.append([pos, length, i // 2])
        else:
            gaps.append([pos, length])
        pos += length
    for file in sorted(files, key=lambda f: -f[2]):
        start, length, _ = file
        for gap in gaps:
            if gap[1] >= length and gap[0] < start:
                file[0] = gap[0]
                gap[0] += length
                gap[1] -= length
                break
    total = 0
    for start, length, file_id in files:
        for offset in range(length):
            total += (start + offset) * file_id
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    digits = parse(text)
    print("part 1:", part_one(digits))
    print("part 2:", part_two(digits))


if __name__ == "__main__":
    main()
