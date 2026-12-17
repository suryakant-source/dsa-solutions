"""Advent of Code 2017 Day 25: The Halting Problem."""

import re


def parse(text):
    begin = re.search(r"Begin in state (\w)\.", text).group(1)
    steps = int(re.search(r"after (\d+) steps", text).group(1))
    rules = {}
    for block in re.split(r"\nIn state ", text)[1:]:
        state = block[0]
        branches = {}
        for chunk in re.split(r"If the current value is ", block)[1:]:
            value = int(chunk[0])
            write = int(re.search(r"Write the value (\d)", chunk).group(1))
            move = 1 if "to the right" in chunk else -1
            nxt = re.search(r"Continue with state (\w)", chunk).group(1)
            branches[value] = (write, move, nxt)
        rules[state] = branches
    return begin, steps, rules


def solve(text):
    begin, steps, rules = parse(text)
    tape = {}
    cursor = 0
    state = begin
    for _ in range(steps):
        value = tape.get(cursor, 0)
        write, move, nxt = rules[state][value]
        tape[cursor] = write
        cursor += move
        state = nxt
    return sum(tape.values()), "single-part puzzle"


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
