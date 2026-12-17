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

    # Two programs, one instruction each per turn, running until neither of
    # them can make progress.  A program waiting on an empty queue is skipped
    # for that turn but is retried every turn, so a value sent later still gets
    # consumed.  Deadlock is "no instruction was executed this turn", not a
    # cached flag: a program that was blocked last turn may have mail now.
    registers = [{"p": 0}, {"p": 1}]
    ips = [0, 0]
    queues = [deque(), deque()]
    sent_by_one = 0
    while True:
        progressed = False
        for pid in (0, 1):
            reg = registers[pid]
            i = ips[pid]
            if not 0 <= i < len(program):
                continue
            ins = program[i]
            op = ins[0]
            if op == "rcv":
                if not queues[pid]:
                    continue
                reg[ins[1]] = queues[pid].popleft()
                ips[pid] = i + 1
                progressed = True
                continue
            if op == "snd":
                queues[1 - pid].append(value(reg, ins[1]))
                if pid == 1:
                    sent_by_one += 1
                ips[pid] = i + 1
            elif op == "set":
                reg[ins[1]] = value(reg, ins[2])
                ips[pid] = i + 1
            elif op == "add":
                reg[ins[1]] = value(reg, ins[1]) + value(reg, ins[2])
                ips[pid] = i + 1
            elif op == "mul":
                reg[ins[1]] = value(reg, ins[1]) * value(reg, ins[2])
                ips[pid] = i + 1
            elif op == "mod":
                reg[ins[1]] = value(reg, ins[1]) % value(reg, ins[2])
                ips[pid] = i + 1
            elif op == "jgz":
                if value(reg, ins[1]) > 0:
                    ips[pid] = i + value(reg, ins[2])
                else:
                    ips[pid] = i + 1
            else:
                ips[pid] = i + 1
            progressed = True
        if not progressed:
            break
    return first, sent_by_one


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
