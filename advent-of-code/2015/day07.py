"""Advent of Code 2015 Day 7: Some Assembly Required."""

MASK = 0xFFFF


def solve(text):
    rules = {}
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        lhs, rhs = line.split(" -> ")
        rules[rhs.strip()] = lhs.strip()

    def evaluate(overrides):
        memo = dict(overrides)

        def val(token):
            if token.isdigit():
                return int(token)
            if token in memo:
                return memo[token]
            parts = rules[token].split()
            if len(parts) == 1:
                r = val(parts[0])
            elif parts[0] == "NOT":
                r = ~val(parts[1]) & MASK
            else:
                a, op, b = parts
                x, y = val(a), val(b)
                if op == "AND":
                    r = x & y
                elif op == "OR":
                    r = x | y
                elif op == "LSHIFT":
                    r = (x << y) & MASK
                else:
                    r = x >> y
            memo[token] = r
            return r

        return val("a")

    part1 = evaluate({})
    part2 = evaluate({"b": part1})
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
