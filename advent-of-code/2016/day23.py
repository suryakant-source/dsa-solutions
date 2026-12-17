"""Advent of Code 2016 Day 23: Safe Cracking."""

REGISTERS = ("a", "b", "c", "d")


def run(program, a_start):
    prog = [line.split() for line in program]
    reg = {r: 0 for r in REGISTERS}
    reg["a"] = a_start

    def value(token):
        return reg[token] if token in reg else int(token)

    def toggle(index):
        if not 0 <= index < len(prog):
            return
        ins = prog[index]
        if len(ins) == 2:
            ins[0] = "dec" if ins[0] == "inc" else "inc"
        else:
            ins[0] = "cpy" if ins[0] == "jnz" else "jnz"

    i = 0
    while 0 <= i < len(prog):
        ins = prog[i]
        op = ins[0]
        # Peephole: the multiply loop that toggling produces.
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
        elif op == "tgl":
            toggle(i + value(ins[1]))
            i += 1
        else:
            i += 1
    return reg["a"]


def solve(text, a1=7, a2=12):
    program = [line.strip() for line in text.splitlines() if line.strip()]
    return run(program, a1), run(program, a2)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
