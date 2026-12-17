"""Advent of Code 2018 Day 5: Alchemical Reduction."""


def react(polymer):
    stack = []
    for unit in polymer:
        if stack and stack[-1] != unit and stack[-1].lower() == unit.lower():
            stack.pop()
        else:
            stack.append(unit)
    return len(stack)


def solve(text):
    polymer = text.strip()
    part1 = react(polymer)
    best = None
    for letter in set(polymer.lower()):
        reduced = [c for c in polymer if c.lower() != letter]
        length = react(reduced)
        if best is None or length < best:
            best = length
    return part1, best


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
