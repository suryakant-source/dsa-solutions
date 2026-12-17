"""Advent of Code 2018 Day 21: Chronal Conversion.

The program compares a computed value against register 0 and halts when they
match, so the first value it ever compares is the answer for part 1, and the
last value it compares before the sequence starts repeating is the answer for
part 2.
"""

import re


def run(program, ip_register, max_steps=100000000):
    registers = [0, 0, 0, 0, 0, 0]
    seen = set()
    order = []
    steps = 0
    while 0 <= registers[ip_register] < len(program):
        steps += 1
        if steps > max_steps:
            break
        ip = registers[ip_register]
        op, a, b, c = program[ip]
        registers[ip_register] = ip
        if op == "addr":
            registers[c] = registers[a] + registers[b]
        elif op == "addi":
            registers[c] = registers[a] + b
        elif op == "mulr":
            registers[c] = registers[a] * registers[b]
        elif op == "muli":
            registers[c] = registers[a] * b
        elif op == "banr":
            registers[c] = registers[a] & registers[b]
        elif op == "bani":
            registers[c] = registers[a] & b
        elif op == "borr":
            registers[c] = registers[a] | registers[b]
        elif op == "bori":
            registers[c] = registers[a] | b
        elif op == "setr":
            registers[c] = registers[a]
        elif op == "seti":
            registers[c] = a
        elif op == "gtir":
            registers[c] = 1 if a > registers[b] else 0
        elif op == "gtri":
            registers[c] = 1 if registers[a] > b else 0
        elif op == "gtrr":
            registers[c] = 1 if registers[a] > registers[b] else 0
        elif op == "eqir":
            registers[c] = 1 if a == registers[b] else 0
        elif op == "eqri":
            registers[c] = 1 if registers[a] == b else 0
        elif op == "eqrr":
            # eqrr with register 0 is the halt test; record what it compares.
            if a == 0:
                value = registers[b]
            elif b == 0:
                value = registers[a]
            else:
                value = None
            if value is not None:
                if value in seen:
                    return order[0], order[-1]
                seen.add(value)
                order.append(value)
            registers[c] = 1 if registers[a] == registers[b] else 0
        registers[ip_register] += 1
    return (order[0] if order else None), (order[-1] if order else None)


def solve(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    ip_register = int(re.search(r"\d+", lines[0]).group(0))
    program = []
    for line in lines[1:]:
        parts = line.split()
        program.append((parts[0], int(parts[1]), int(parts[2]), int(parts[3])))
    return run(program, ip_register)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
