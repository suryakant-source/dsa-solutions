"""Advent of Code 2016 Day 10: Balance Bots."""

import re
from collections import defaultdict


def solve(text, wanted=(61, 17)):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    bots = defaultdict(list)
    rules = {}
    outputs = {}
    for line in lines:
        if line.startswith("value "):
            value, bot = [int(v) for v in re.findall(r"\d+", line)]
            bots[bot].append(value)
        else:
            m = re.match(r"bot (\d+) gives low to (\w+) (\d+) and high to (\w+) (\d+)", line)
            rules[int(m.group(1))] = ((m.group(2), int(m.group(3))), (m.group(4), int(m.group(5))))

    wanted = tuple(sorted(wanted))
    part1 = None
    progress = True
    while progress:
        progress = False
        for bot, chips in list(bots.items()):
            if len(chips) == 2 and bot in rules:
                low, high = sorted(chips)
                if (low, high) == wanted and part1 is None:
                    part1 = bot
                (low_kind, low_id), (high_kind, high_id) = rules[bot]
                bots[bot] = []
                if low_kind == "bot":
                    bots[low_id].append(low)
                else:
                    outputs[low_id] = low
                if high_kind == "bot":
                    bots[high_id].append(high)
                else:
                    outputs[high_id] = high
                progress = True
    part2 = outputs[0] * outputs[1] * outputs[2]
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
