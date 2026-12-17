"""Advent of Code 2017 Day 2: Corruption Checksum."""


def solve(text):
    rows = [[int(x) for x in line.split()] for line in text.splitlines() if line.strip()]
    part1 = sum(max(row) - min(row) for row in rows)
    part2 = 0
    for row in rows:
        done = False
        for i, a in enumerate(row):
            for j, b in enumerate(row):
                if i != j and a % b == 0:
                    part2 += a // b
                    done = True
                    break
            if done:
                break
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
