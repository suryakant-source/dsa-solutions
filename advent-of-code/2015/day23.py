"""Advent of Code 2015 Day 23: Opening the Turing Lock."""


def run(program, a_start):
    reg = {"a": a_start, "b": 0}
    i = 0
    while 0 <= i < len(program):
        parts = program[i].replace(",", "").split()
        op = parts[0]
        if op == "hlf":
            reg[parts[1]] //= 2
            i += 1
        elif op == "tpl":
            reg[parts[1]] *= 3
            i += 1
        elif op == "inc":
            reg[parts[1]] += 1
            i += 1
        elif op == "jmp":
            i += int(parts[1])
        elif op == "jie":
            i += int(parts[2]) if reg[parts[1]] % 2 == 0 else 1
        else:  # jio
            i += int(parts[2]) if reg[parts[1]] == 1 else 1
    return reg["b"]


def solve(text):
    program = [line.strip() for line in text.splitlines() if line.strip()]
    return run(program, 0), run(program, 1)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
