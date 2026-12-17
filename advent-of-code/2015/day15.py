"""Advent of Code 2015 Day 15: Science for Hungry People."""

import re


def parse(text):
    ingredients = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        ingredients.append(tuple(int(x) for x in re.findall(r"-?\d+", line)))
    return ingredients


def compositions(n, total):
    if n == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for rest in compositions(n - 1, total - i):
            yield (i,) + rest


def solve(text, teaspoons=100, calories=500):
    ingredients = parse(text)
    best = 0
    best_with_calories = 0
    for amounts in compositions(len(ingredients), teaspoons):
        totals = [0, 0, 0, 0]
        cals = 0
        for amount, values in zip(amounts, ingredients):
            for k in range(4):
                totals[k] += values[k] * amount
            cals += values[4] * amount
        score = 1
        for k in range(4):
            score *= max(0, totals[k])
        if score > best:
            best = score
        if cals == calories and score > best_with_calories:
            best_with_calories = score
    return best, best_with_calories


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
