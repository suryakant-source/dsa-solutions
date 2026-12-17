#!/usr/bin/env python3
"""AoC 2020 Day 19: Monster Messages."""
import sys


def parse(path):
    rules = {}
    msgs = []
    seen_msg = False
    for line in open(path).read().splitlines():
        line = line.strip()
        if not line:
            seen_msg = True
            continue
        if not seen_msg and ":" in line and not line[0].isalpha():
            n, rest = line.split(":", 1)
            alts = []
            for alt in rest.split("|"):
                seq = []
                for tok in alt.split():
                    if tok.startswith('"'):
                        seq.append(tok.strip('"'))
                    else:
                        seq.append(int(tok))
                alts.append(seq)
            rules[int(n)] = alts
        else:
            msgs.append(line)
    return rules, msgs


def count(rules, msgs, part2):
    total = 0
    for s in msgs:
        memo = {}

        def match_rule(n, i):
            if part2 and n == 8:
                return match8(i)
            if part2 and n == 11:
                return match11(i)
            key = (n, i)
            if key in memo:
                return memo[key]
            memo[key] = set()
            ends = set()
            for alt in rules[n]:
                ends |= match_seq(alt, i)
            memo[key] = ends
            return ends

        def match_seq(seq, i):
            cur = {i}
            for item in seq:
                nxt = set()
                for p in cur:
                    if isinstance(item, str):
                        if p < len(s) and s[p] == item:
                            nxt.add(p + 1)
                    else:
                        nxt |= match_rule(item, p)
                cur = nxt
                if not cur:
                    break
            return cur

        def match8(i):
            ends = set()
            cur = {i}
            while cur:
                nxt = set()
                for p in cur:
                    nxt |= match_rule(42, p)
                nxt -= ends
                if not nxt:
                    break
                ends |= nxt
                cur = nxt
            return ends

        def match11(i):
            ends = set()
            frontier = {i}
            k = 0
            while frontier:
                k += 1
                nxt = set()
                for p in frontier:
                    nxt |= match_rule(42, p)
                if not nxt:
                    break
                for p in nxt:
                    cur = {p}
                    for _ in range(k):
                        step = set()
                        for q in cur:
                            step |= match_rule(31, q)
                        cur = step
                        if not cur:
                            break
                    ends |= cur
                frontier = nxt
            return ends

        if len(s) in match_rule(0, 0):
            total += 1
    return total


def main():
    rules, msgs = parse("input.txt")
    print("Part 1:", count(rules, msgs, False))
    print("Part 2:", count(rules, msgs, True))


if __name__ == "__main__":
    main()
