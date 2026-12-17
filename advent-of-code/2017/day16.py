"""Advent of Code 2017 Day 16: Permutation Promenade."""


def dance(programs, moves):
    line = list(programs)
    for move in moves:
        kind = move[0]
        if kind == "s":
            n = int(move[1:])
            line = line[-n:] + line[:-n]
        elif kind == "x":
            a, b = (int(v) for v in move[1:].split("/"))
            line[a], line[b] = line[b], line[a]
        else:
            a, b = move[1:].split("/")
            i, j = line.index(a), line.index(b)
            line[i], line[j] = line[j], line[i]
    return "".join(line)


def solve(text, programs="abcdefghijklmnop", rounds=1000000000):
    moves = [m.strip() for m in text.strip().split(",") if m.strip()]
    start = programs
    part1 = dance(start, moves)
    seen = {}
    current = start
    order = []
    step = 0
    while current not in seen:
        seen[current] = step
        order.append(current)
        current = dance(current, moves)
        step += 1
    cycle = step - seen[current]
    index = (rounds - seen[current]) % cycle + seen[current]
    return part1, order[index]


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
