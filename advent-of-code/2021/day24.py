#!/usr/bin/env python3
"""AoC 2021 Day 24: Arithmetic Logic Unit.

Every block of MONAD has the same shape, so it reduces to
  z2 = z // A;  if w != z % 26 + B: z2 = z2 * 26 + w + C
A block with A=1 pushes the level (w + C); a block with A=26 pops the level
left by an earlier A=1 block, and only keeps z bounded when
  w_pop == w_push + C_push + B_pop
MONAD ends with z == 0 exactly when every pop matches its push, so the
digits are chosen pair by pair.
"""
import sys

TEMPLATE = ["inp", "mul x 0", "add x z", "mod x 26", "div z", "add x", "eql x w",
            "eql x 0", "mul y 0", "add y 25", "mul y x", "add y 1", "mul z y",
            "mul y 0", "add y w", "add y", "mul y x", "add z y"]
HEADS = ["inp", "mul", "add", "mod", "div", "eql"]


def main():
    lines = [l.strip() for l in open("input.txt").read().splitlines() if l.strip()]
    if len(lines) % 18:
        sys.stderr.write("input is not 14 blocks of 18 instructions\n")
        sys.exit(1)
    blocks = []
    for i in range(0, len(lines), 18):
        chunk = lines[i:i + 18]
        for j, want in enumerate(TEMPLATE):
            got = chunk[j].split()
            if not got or got[0] != want.split()[0]:
                sys.stderr.write(f"block {i // 18} line {j}: unexpected {chunk[j]!r}\n")
                sys.exit(1)
        blocks.append((int(chunk[4].split()[2]), int(chunk[5].split()[2]), int(chunk[15].split()[2])))

    stack = []
    pairs = []
    for idx, (A, B, C) in enumerate(blocks):
        if A == 1:
            stack.append((idx, C))
        elif A == 26:
            if not stack:
                sys.stderr.write("pop with empty stack\n")
                sys.exit(1)
            pidx, C = stack.pop()
            pairs.append((pidx, idx, C + B))
        else:
            sys.stderr.write(f"unexpected div z {A}\n")
            sys.exit(1)
    if stack:
        sys.stderr.write("unclosed push blocks\n")
        sys.exit(1)

    def build(pick):
        digits = [None] * len(blocks)
        for pidx, qidx, off in pairs:
            wp = pick(off)
            if wp is None or not (1 <= wp <= 9) or not (1 <= wp + off <= 9):
                return None
            digits[pidx] = str(wp)
            digits[qidx] = str(wp + off)
        return "".join(digits)

    biggest = build(lambda off: min(9, 9 - off))
    smallest = build(lambda off: max(1, 1 - off))
    print("Part 1:", biggest)
    print("Part 2:", smallest)


if __name__ == "__main__":
    main()
