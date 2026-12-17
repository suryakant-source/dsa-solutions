"""Advent of Code 2017 Day 8: I Heard You Like Registers."""


def solve(text):
    registers = {}
    highest_ever = 0
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        target, op, amount = parts[0], parts[1], int(parts[2])
        cond_reg, cond_op, cond_value = parts[4], parts[5], int(parts[6])
        current = registers.get(cond_reg, 0)
        ok = {
            ">": current > cond_value,
            "<": current < cond_value,
            ">=": current >= cond_value,
            "<=": current <= cond_value,
            "==": current == cond_value,
            "!=": current != cond_value,
        }[cond_op]
        if ok:
            value = registers.get(target, 0)
            registers[target] = value + amount if op == "inc" else value - amount
            highest_ever = max(highest_ever, registers[target])
    return max(registers.values()) if registers else 0, highest_ever


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
