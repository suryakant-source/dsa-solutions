"""Advent of Code 2016 Day 25: Clock Signal."""

REGISTERS = ("a", "b", "c", "d")
WANTED = [0, 1] * 8


def run(program, a_start, limit=2000000):
    prog = [line.split() for line in program]
    reg = {r: 0 for r in REGISTERS}
    reg["a"] = a_start

    def value(token):
        return reg[token] if token in reg else int(token)

    output = []
    i = 0
    steps = 0
    while 0 <= i < len(prog) and steps < limit:
        steps += 1
        ins = prog[i]
        op = ins[0]
        if (op == "cpy" and i + 5 < len(prog)
                and prog[i + 1][0] == "inc"
                and prog[i + 2][0] == "dec" and prog[i + 2][1] == ins[2]
                and prog[i + 3][0] == "jnz" and prog[i + 3][1] == ins[2] and prog[i + 3][2] == "-2"
                and prog[i + 4][0] == "dec"
                and prog[i + 5][0] == "jnz" and prog[i + 5][1] == prog[i + 4][1]
                and prog[i + 5][2] == "-5"):
            reg[prog[i + 1][1]] += value(ins[1]) * value(prog[i + 4][1])
            reg[ins[2]] = 0
            reg[prog[i + 4][1]] = 0
            i += 6
            continue
        if op == "cpy":
            if ins[2] in reg:
                reg[ins[2]] = value(ins[1])
            i += 1
        elif op == "inc":
            reg[ins[1]] += 1
            i += 1
        elif op == "dec":
            reg[ins[1]] -= 1
            i += 1
        elif op == "jnz":
            i += value(ins[2]) if value(ins[1]) != 0 else 1
        elif op == "out":
            output.append(value(ins[1]))
            if len(output) == len(WANTED):
                return output
            i += 1
        else:
            i += 1
    return output


def solve(text, start=1):
    program = [line.strip() for line in text.splitlines() if line.strip()]
    a = start
    while True:
        if run(program, a) == WANTED:
            return a, "single-part puzzle"
        a += 1


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
