"""Advent of Code 2017 Day 6: Memory Reallocation."""


def solve(text):
    banks = tuple(int(x) for x in text.split())
    seen = {}
    cycles = 0
    while banks not in seen:
        seen[banks] = cycles
        banks = list(banks)
        chosen = banks.index(max(banks))
        blocks = banks[chosen]
        banks[chosen] = 0
        i = chosen
        for _ in range(blocks):
            i = (i + 1) % len(banks)
            banks[i] += 1
        banks = tuple(banks)
        cycles += 1
    return cycles, cycles - seen[banks]


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
