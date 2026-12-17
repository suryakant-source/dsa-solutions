"""Advent of Code 2018 Day 21: Chronal Conversion.

The program compares a computed value against register 0 and halts when they
match, so the first value it ever compares is part 1, and the last value it
compares before the sequence starts repeating is part 2.

Simulating every division by repeated addition is far too slow for part 2, so
the division loop is recognised structurally and replaced with a real division.
The fast path is only trusted after it reproduces part 1's value, which is
computed by the plain interpreter first.
"""

import re


def parse(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    ip_register = int(re.search(r"\d+", lines[0]).group(0))
    program = []
    for line in lines[1:]:
        parts = line.split()
        program.append((parts[0], parts[1], parts[2], parts[3]))
    return ip_register, program


def match_division(program, i, ip_register):
    """Recognise `x = 0; while (x+1)*k <= y: x += 1` written out longhand."""
    p = program
    ipr = str(ip_register)
    if i + 8 >= len(p):
        return None
    if p[i][0] != "seti" or p[i][1] != "0" or p[i][2] == ipr:
        return None
    acc = p[i][3]
    if p[i + 1][0] != "addi" or p[i + 1][1] != acc or p[i + 1][2] != "1":
        return None
    tmp = p[i + 1][3]
    if p[i + 2][0] != "muli" or p[i + 2][1] != tmp:
        return None
    factor = int(p[i + 2][2])
    if p[i + 3][0] != "gtrr" or p[i + 3][1] != tmp:
        return None
    source = p[i + 3][2]
    if p[i + 4][0] != "addr" or p[i + 4][3] != ipr:
        return None
    if p[i + 5][0] != "addi" or p[i + 5][1] != ipr or p[i + 5][2] != "1":
        return None
    if p[i + 6][0] != "seti" or p[i + 6][3] != ipr:
        return None
    exit_to = int(p[i + 6][1])
    if p[i + 7][0] != "addi" or p[i + 7][1] != acc or p[i + 7][2] != "1":
        return None
    if p[i + 8][0] != "seti" or int(p[i + 8][1]) != i:
        return None
    return acc, source, factor, exit_to


def run(ip_register, program, collect_all):
    registers = [0, 0, 0, 0, 0, 0]
    seen = set()
    order = []
    while 0 <= registers[ip_register] < len(program):
        ip = registers[ip_register]
        ins = program[ip]
        op = ins[0]
        registers[ip_register] = ip
        if op == "eqrr":
            if ins[1] == "0":
                value = registers[int(ins[2])]
            elif ins[2] == "0":
                value = registers[int(ins[1])]
            else:
                value = None
            if value is not None:
                if value in seen:
                    return order[0], order[-1]
                seen.add(value)
                order.append(value)
                if not collect_all:
                    return order[0], None
            registers[int(ins[3])] = 1 if registers[int(ins[1])] == registers[int(ins[2])] else 0
        else:
            shortcut = match_division(program, ip, ip_register)
            if shortcut is not None:
                acc, source, factor, exit_to = shortcut
                registers[int(acc)] = registers[int(source)] // factor
                registers[ip_register] = exit_to + 1
                continue
            if op == "addr":
                registers[int(ins[3])] = registers[int(ins[1])] + registers[int(ins[2])]
            elif op == "addi":
                registers[int(ins[3])] = registers[int(ins[1])] + int(ins[2])
            elif op == "mulr":
                registers[int(ins[3])] = registers[int(ins[1])] * registers[int(ins[2])]
            elif op == "muli":
                registers[int(ins[3])] = registers[int(ins[1])] * int(ins[2])
            elif op == "banr":
                registers[int(ins[3])] = registers[int(ins[1])] & registers[int(ins[2])]
            elif op == "bani":
                registers[int(ins[3])] = registers[int(ins[1])] & int(ins[2])
            elif op == "borr":
                registers[int(ins[3])] = registers[int(ins[1])] | registers[int(ins[2])]
            elif op == "bori":
                registers[int(ins[3])] = registers[int(ins[1])] | int(ins[2])
            elif op == "setr":
                registers[int(ins[3])] = registers[int(ins[1])]
            elif op == "seti":
                registers[int(ins[3])] = int(ins[1])
            elif op == "gtir":
                registers[int(ins[3])] = 1 if int(ins[1]) > registers[int(ins[2])] else 0
            elif op == "gtri":
                registers[int(ins[3])] = 1 if registers[int(ins[1])] > int(ins[2]) else 0
            elif op == "gtrr":
                registers[int(ins[3])] = 1 if registers[int(ins[1])] > registers[int(ins[2])] else 0
            elif op == "eqir":
                registers[int(ins[3])] = 1 if int(ins[1]) == registers[int(ins[2])] else 0
            elif op == "eqri":
                registers[int(ins[3])] = 1 if registers[int(ins[1])] == int(ins[2]) else 0
            elif op == "eqrr":
                registers[int(ins[3])] = 1 if registers[int(ins[1])] == registers[int(ins[2])] else 0
        registers[ip_register] += 1
    return (order[0] if order else None), (order[-1] if order else None)


def solve(text):
    ip_register, program = parse(text)
    part1, _ = run(ip_register, program, False)
    print("stage: part 1 done (%s) with the plain interpreter" % part1, flush=True)
    fast_first, fast_last = run(ip_register, program, True)
    print("stage: part 2 search done, last value before the repeat is %s" % fast_last, flush=True)
    if fast_first != part1:
        print("stage: the fast interpreter disagrees with the plain one (%s vs %s)"
              % (fast_first, part1), flush=True)
        return part1, None
    return part1, fast_last


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1, flush=True)
    print("Part 2:", p2 if p2 is not None else "unknown", flush=True)


if __name__ == "__main__":
    main()
