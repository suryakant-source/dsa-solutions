"""Advent of Code 2016 Day 12: Leonardo's Monorail."""


def run(program, registers):
    reg = dict(registers)
    i = 0
    while 0 <= i < len(program):
        parts = program[i].split()
        op = parts[0]
        if op == "cpy":
            src, dst = parts[1], parts[2]
            reg[dst] = reg[src] if src in reg else int(src)
            i += 1
        elif op == "inc":
            reg[parts[1]] += 1
            i += 1
        elif op == "dec":
            reg[parts[1]] -= 1
            i += 1
        elif op == "jnz":
            src, off = parts[1], parts[2]
            value = reg[src] if src in reg else int(src)
            i += int(off) if value != 0 else 1
        else:
            i += 1
    return reg


def solve(text):
    program = [line.strip() for line in text.splitlines() if line.strip()]
    part1 = run(program, {"a": 0, "b": 0, "c": 0, "d": 0})["a"]
    part2 = run(program, {"a": 0, "b": 0, "c": 1, "d": 0})["a"]
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
