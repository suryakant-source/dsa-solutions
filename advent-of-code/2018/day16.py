"""Advent of Code 2018 Day 16: Chronal Classification."""

import re


def operations():
    def addr(r, a, b, c):
        r[c] = r[a] + r[b]
    def addi(r, a, b, c):
        r[c] = r[a] + b
    def mulr(r, a, b, c):
        r[c] = r[a] * r[b]
    def muli(r, a, b, c):
        r[c] = r[a] * b
    def banr(r, a, b, c):
        r[c] = r[a] & r[b]
    def bani(r, a, b, c):
        r[c] = r[a] & b
    def borr(r, a, b, c):
        r[c] = r[a] | r[b]
    def bori(r, a, b, c):
        r[c] = r[a] | b
    def setr(r, a, b, c):
        r[c] = r[a]
    def seti(r, a, b, c):
        r[c] = a
    def gtir(r, a, b, c):
        r[c] = 1 if a > r[b] else 0
    def gtri(r, a, b, c):
        r[c] = 1 if r[a] > b else 0
    def gtrr(r, a, b, c):
        r[c] = 1 if r[a] > r[b] else 0
    def eqir(r, a, b, c):
        r[c] = 1 if a == r[b] else 0
    def eqri(r, a, b, c):
        r[c] = 1 if r[a] == b else 0
    def eqrr(r, a, b, c):
        r[c] = 1 if r[a] == r[b] else 0
    return [addr, addi, mulr, muli, banr, bani, borr, bori, setr, seti,
            gtir, gtri, gtrr, eqir, eqri, eqrr]


def solve(text):
    blocks = text.split("\n\n")
    samples = []
    program = []
    for block in blocks:
        lines = [line for line in block.strip().splitlines() if line.strip()]
        if lines and lines[0].startswith("Before:"):
            before = [int(v) for v in re.findall(r"\d+", lines[0])]
            instruction = [int(v) for v in re.findall(r"\d+", lines[1])]
            after = [int(v) for v in re.findall(r"\d+", lines[2])]
            samples.append((before, instruction, after))
        else:
            for line in lines:
                nums = [int(v) for v in re.findall(r"\d+", line)]
                if len(nums) == 4:
                    program.append(nums)

    ops = operations()
    part1 = 0
    possible = {op: set(range(16)) for op in range(16)}
    for before, (opcode, a, b, c), after in samples:
        matching = set()
        for i, op in enumerate(ops):
            registers = list(before)
            op(registers, a, b, c)
            if registers == after:
                matching.add(i)
        if len(matching) >= 3:
            part1 += 1
        possible[opcode] &= matching

    mapping = {}
    while len(mapping) < 16:
        progress = False
        for opcode, candidates in possible.items():
            if opcode in mapping:
                continue
            remaining = candidates - set(mapping.values())
            if len(remaining) == 1:
                mapping[opcode] = remaining.pop()
                progress = True
                break
        if not progress:
            break
    registers = [0, 0, 0, 0]
    for opcode, a, b, c in program:
        if opcode in mapping:
            ops[mapping[opcode]](registers, a, b, c)
    return part1, registers[0]


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
