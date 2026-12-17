"""Advent of Code 2024, day 17."""

import re
import sys
from pathlib import Path


def parse(text):
    nums = [int(v) for v in re.findall(r"\d+", text)]
    a, b, c = nums[0], nums[1], nums[2]
    program = nums[3:]
    return a, b, c, program


def run(a, b, c, program):
    regs = {"a": a, "b": b, "c": c}
    out = []
    ip = 0

    def combo(value):
        if value <= 3:
            return value
        return regs[("a", "b", "c")[value - 4]]

    while ip < len(program):
        op = program[ip]
        arg = program[ip + 1] if ip + 1 < len(program) else 0
        if op == 0:
            regs["a"] = regs["a"] >> combo(arg)
        elif op == 1:
            regs["b"] ^= arg
        elif op == 2:
            regs["b"] = combo(arg) % 8
        elif op == 3:
            if regs["a"] != 0:
                ip = arg
                continue
        elif op == 4:
            regs["b"] ^= regs["c"]
        elif op == 5:
            out.append(combo(arg) % 8)
        elif op == 6:
            regs["b"] = regs["a"] >> combo(arg)
        elif op == 7:
            regs["c"] = regs["a"] >> combo(arg)
        ip += 2
    return out


def part_one(text):
    a, b, c, program = parse(text)
    return ",".join(str(v) for v in run(a, b, c, program))


def part_two(text):
    _, b, c, program = parse(text)
    candidates = [0]
    for depth in range(len(program), 0, -1):
        target = program[depth - 1 :]
        nxt = []
        for prefix in candidates:
            for digit in range(8):
                value = prefix * 8 + digit
                if run(value, b, c, program) == target:
                    nxt.append(value)
        candidates = nxt
    return min(candidates)


def main():
    path = Path(__file__).with_name("input.txt")
    text = path.read_text() if path.exists() else sys.stdin.read()
    print("part 1:", part_one(text))
    print("part 2:", part_two(text))


if __name__ == "__main__":
    main()
