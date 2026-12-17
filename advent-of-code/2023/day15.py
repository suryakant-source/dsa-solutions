"""Advent of Code 2023, day 15."""

import sys
from pathlib import Path


def parse(text):
    return text.strip().split(",")


def hash_value(step):
    value = 0
    for ch in step:
        value = ((value + ord(ch)) * 17) % 256
    return value


def part_one(steps):
    return sum(hash_value(step) for step in steps)


def part_two(steps):
    boxes = [[] for _ in range(256)]
    for step in steps:
        if step.endswith("-"):
            label = step[:-1]
            box = boxes[hash_value(label)]
            boxes[hash_value(label)] = [pair for pair in box if pair[0] != label]
        else:
            label, focal = step.split("=")
            box = boxes[hash_value(label)]
            focal = int(focal)
            for i, (name, _) in enumerate(box):
                if name == label:
                    box[i] = (label, focal)
                    break
            else:
                box.append((label, focal))
    total = 0
    for index, box in enumerate(boxes):
        for slot, (label, focal) in enumerate(box):
            total += (index + 1) * (slot + 1) * focal
    return total


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    steps = parse(text)
    print("part 1:", part_one(steps))
    print("part 2:", part_two(steps))


if __name__ == "__main__":
    main()
