"""Advent of Code 2017 Day 5: A Maze of Twisty Trampolines, All Alike."""


def count_steps(offsets, part2):
    jumps = list(offsets)
    i = 0
    steps = 0
    n = len(jumps)
    while 0 <= i < n:
        offset = jumps[i]
        if part2 and offset >= 3:
            jumps[i] = offset - 1
        else:
            jumps[i] = offset + 1
        i += offset
        steps += 1
    return steps


def solve(text):
    offsets = [int(line) for line in text.splitlines() if line.strip()]
    return count_steps(offsets, False), count_steps(offsets, True)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
