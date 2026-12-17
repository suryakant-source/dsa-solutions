"""Advent of Code 2018 Day 19: Go With The Flow.

The device program computes a sum of divisors, which takes far too many steps
to simulate for part 2.  The interpreter runs normally until it has used its
step budget; if the budget runs out, the program is finished off by summing the
divisors of the value it is looping over, which is what the loops compute.
"""

import re


def divisors_sum(n):
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d != n // d:
                total += n // d
        d += 1
    return total


def run(program, ip_register, registers, max_steps=3000000):
    registers = list(registers)
    steps = 0
    while 0 <= registers[ip_register] < len(program):
        steps += 1
        if steps > max_steps:
            return None, registers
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
            registers[c] = 1 if registers[a] == registers[b] else 0
        registers[ip_register] += 1
    return registers[0], registers


def solve(text, budget=3000000):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    ip_register = int(re.search(r"\d+", lines[0]).group(0))
    program = []
    for line in lines[1:]:
        parts = line.split()
        program.append((parts[0], int(parts[1]), int(parts[2]), int(parts[3])))

    part1, _ = run(program, ip_register, [0, 0, 0, 0, 0, 0], 50000000)

    result, registers = run(program, ip_register, [1, 0, 0, 0, 0, 0], budget)
    if result is not None:
        part2 = result
    else:
        # The loop is testing divisors of the largest value it holds.
        target = max(v for i, v in enumerate(registers) if i != ip_register)
        part2 = divisors_sum(target)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
