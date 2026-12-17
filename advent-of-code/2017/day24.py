"""Advent of Code 2017 Day 24: Electromagnetic Moat."""


def solve(text):
    components = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        a, b = (int(v) for v in line.split("/"))
        components.append((a, b))

    best_strength = 0
    best_long = (0, 0)  # (length, strength)

    def search(port, used, strength, length):
        nonlocal best_strength, best_long
        if strength > best_strength:
            best_strength = strength
        if (length, strength) > best_long:
            best_long = (length, strength)
        for i, (a, b) in enumerate(components):
            if i in used:
                continue
            if a == port:
                used.add(i)
                search(b, used, strength + a + b, length + 1)
                used.discard(i)
            elif b == port:
                used.add(i)
                search(a, used, strength + a + b, length + 1)
                used.discard(i)

    search(0, set(), 0, 0)
    return best_strength, best_long[1]


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
