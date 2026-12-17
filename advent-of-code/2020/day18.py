#!/usr/bin/env python3
"""AoC 2020 Day 18: Operation Order."""
import sys


def evaluate(expr, add_first):
    tokens = expr.replace("(", " ( ").replace(")", " ) ").split()
    pos = [0]

    def parse():
        if add_first:
            value = parse_product()
        else:
            value = parse_sum()
        return value

    def parse_sum():
        value = parse_atom()
        while pos[0] < len(tokens) and tokens[pos[0]] in "+*":
            op = tokens[pos[0]]
            pos[0] += 1
            rhs = parse_atom()
            value = value + rhs if op == "+" else value * rhs
        return value

    def parse_product():
        value = parse_sum2()
        while pos[0] < len(tokens) and tokens[pos[0]] == "*":
            pos[0] += 1
            value *= parse_sum2()
        return value

    def parse_sum2():
        value = parse_atom()
        while pos[0] < len(tokens) and tokens[pos[0]] == "+":
            pos[0] += 1
            value += parse_atom()
        return value

    def parse_atom():
        tok = tokens[pos[0]]
        if tok == "(":
            pos[0] += 1
            v = parse_product() if add_first else parse_sum()
            pos[0] += 1  # skip )
            return v
        pos[0] += 1
        return int(tok)

    return parse()


def main():
    lines = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    print("Part 1:", sum(evaluate(l, False) for l in lines))
    print("Part 2:", sum(evaluate(l, True) for l in lines))


if __name__ == "__main__":
    main()
