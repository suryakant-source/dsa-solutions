"""Advent of Code 2017 Day 4: High-Entropy Passphrases."""


def solve(text):
    phrases = [line.split() for line in text.splitlines() if line.strip()]
    part1 = sum(1 for words in phrases if len(set(words)) == len(words))
    part2 = sum(1 for words in phrases
                 if len({tuple(sorted(w)) for w in words}) == len(words))
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
