"""Advent of Code 2017 Day 18: Duet."""

from collections import deque


def value(registers, token):
    return registers.get(token, 0) if not token.lstrip("-").isdigit() else int(token)


def part1(program):
    registers = {}
    sound = None
    i = 0
    while 0 <= i < len(program):
        ins = program[i]
        op = ins[0]
        if op == "snd":
            sound = value(registers, ins[1])
        elif op == "set":
            registers[ins[1]] = value(registers, ins[2])
        elif op == "add":
            registers[ins[1]] = value(registers, ins[1]) + value(registers, ins[2])
        elif op == "mul":
            registers[ins[1]] = value(registers, ins[1]) * value(registers, ins[2])
        elif op == "mod":
            registers[ins[1]] = value(registers, ins[1]) % value(registers, ins[2])
        elif op == "rcv":
            if value(registers, ins[1]) != 0:
                return sound
        elif op == "jgz":
            if value(registers, ins[1]) > 0:
                i += value(registers, ins[2])
                continue
        i += 1
    return None


def part2(program, program_id):
    """Run one program of the duet pair to completion, counting its sends."""
    registers = {"p": program_id}
    inbox = deque()
    outbox = []
    i = 0
    while 0 <= i < len(program):
        ins = program[i]
        op = ins[0]
        if op == "snd":
            outbox.append(value(registers, ins[1]))
        elif op == "set":
            registers[ins[1]] = value(registers, ins[2])
        elif op == "add":
            registers[ins[1]] = value(registers, ins[1]) + value(registers, ins[2])
        elif op == "mul":
            registers[ins[1]] = value(registers, ins[1]) * value(registers, ins[2])
        elif op == "mod":
            registers[ins[1]] = value(registers, ins[1]) % value(registers, ins[2])
        elif op == "rcv":
            if not inbox:
                return outbox, registers, i
            registers[ins[1]] = inbox.popleft()
        elif op == "jgz":
            if value(registers, ins[1]) > 0:
                i += value(registers, ins[2])
                continue
        i += 1
    return outbox, registers, None


def solve(text):
    program = [line.split() for line in text.splitlines() if line.strip()]
    first = part1(program)

    # Two programs exchanging values until both are blocked.
    queues = {0: deque(), 1: deque()}
    states = {0: ({"p": 0}, 0), 1: ({"p": 1}, 0)}
    sent_by_one = 0
    blocked = {0: False, 1: False}
    while not all(blocked.values()):
        for pid in (0, 1):
            registers, i = states[pid]
            blocked[pid] = False
            program_list = program
            while 0 <= i < len(program_list):
                ins = program_list[i]
                op = ins[0]
                if op == "snd":
                    queues[1 - pid].append(value(registers, ins[1]))
                    if pid == 1:
                        sent_by_one += 1
                elif op == "set":
                    registers[ins[1]] = value(registers, ins[2])
                elif op == "add":
                    registers[ins[1]] = value(registers, ins[1]) + value(registers, ins[2])
                elif op == "mul":
                    registers[ins[1]] = value(registers, ins[1]) * value(registers, ins[2])
                elif op == "mod":
                    registers[ins[1]] = value(registers, ins[1]) % value(registers, ins[2])
                elif op == "rcv":
                    if not queues[pid]:
                        blocked[pid] = True
                        break
                    registers[ins[1]] = queues[pid].popleft()
                elif op == "jgz":
                    if value(registers, ins[1]) > 0:
                        i += value(registers, ins[2])
                        continue
                i += 1
            states[pid] = (registers, i)
    return first, sent_by_one


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
