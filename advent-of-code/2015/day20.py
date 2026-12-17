"""Advent of Code 2015 Day 20: Infinite Elves and Infinite Houses."""


def first_house(target, limit, per_elf, max_visits):
    presents = [0] * (limit + 1)
    if max_visits is None:
        for elf in range(1, limit + 1):
            for house in range(elf, limit + 1, elf):
                presents[house] += per_elf * elf
    else:
        # Elf `elf` visits house elf*q for q = 1..max_visits, so walking the
        # quotients q instead of the elves keeps this to ~limit*ln(max_visits).
        for q in range(1, max_visits + 1):
            for house in range(q, limit + 1, q):
                presents[house] += per_elf * (house // q)
    for house in range(1, limit + 1):
        if presents[house] >= target:
            return house
    return None


def solve(text):
    target = int(text.strip())
    limit = 1000
    while True:
        part1 = first_house(target, limit, 10, None)
        part2 = first_house(target, limit, 11, 50)
        if part1 is not None and part2 is not None:
            return part1, part2
        limit *= 2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
