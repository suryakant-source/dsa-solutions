"""Advent of Code 2017 Day 9: Stream Processing."""


def solve(text):
    stream = text.strip()
    score = 0
    depth = 0
    garbage = 0
    in_garbage = False
    i = 0
    while i < len(stream):
        ch = stream[i]
        if in_garbage:
            if ch == "!":
                i += 2
                continue
            if ch == ">":
                in_garbage = False
            else:
                garbage += 1
        elif ch == "<":
            in_garbage = True
        elif ch == "{":
            depth += 1
            score += depth
        elif ch == "}":
            depth -= 1
        i += 1
    return score, garbage


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
