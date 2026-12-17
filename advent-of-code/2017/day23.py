"""Advent of Code 2017 Day 23: Coprocessor Conflagration.

Part 1 runs the coprocessor interpreter directly.  Part 2 would need about a
billion interpreter steps, because with a = 1 the program becomes a nested
loop that counts composite numbers.  So part 2 reads the two bounds and the
stride out of the program itself and counts the composites directly, which is
exactly what those loops compute.
"""

import re


def value(registers, token):
    return registers.get(token, 0) if not token.lstrip("-").isdigit() else int(token)


def run(program, a_start=0, max_steps=20000000):
    registers = {chr(ord("a") + i): 0 for i in range(8)}
    registers["a"] = a_start
    muls = 0
    i = 0
    steps = 0
    while 0 <= i < len(program) and steps < max_steps:
        steps += 1
        ins = program[i]
        op = ins[0]
        if op == "set":
            registers[ins[1]] = value(registers, ins[2])
        elif op == "sub":
            registers[ins[1]] = value(registers, ins[1]) - value(registers, ins[2])
        elif op == "mul":
            registers[ins[1]] = value(registers, ins[1]) * value(registers, ins[2])
            muls += 1
        elif op == "jnz":
            if value(registers, ins[1]) != 0:
                i += value(registers, ins[2])
                continue
        i += 1
    return muls, registers, steps


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def part2(program):
    """Follow the program's own prologue to find the range it scans."""
    text = [" ".join(ins) for ins in program]
    joined = "\n".join(text)
    m = re.search(r"set b (-?\d+)\nset c b\njnz a 2\njnz 1 5\nmul b (-?\d+)\n"
                  r"sub b (-?\d+)\nset c b\nsub c (-?\d+)", joined)
    if not m:
        return None
    start = int(m.group(1)) * int(m.group(2)) + abs(int(m.group(3)))
    end = start + abs(int(m.group(4)))
    stride = None
    for line in text:
        parts = line.split()
        if len(parts) == 3 and parts[0] == "sub" and parts[1] == "b" and parts[2].startswith("-"):
            stride = abs(int(parts[2]))
    if stride is None:
        return None
    return sum(1 for b in range(start, end + 1, stride) if not is_prime(b))


def solve(text):
    program = [line.split() for line in text.splitlines() if line.strip()]
    muls, _, _ = run(program, 0)
    return muls, part2(program)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
