"""Advent of Code 2018 Day 24: Immune System Simulator 20XX."""

import re


def parse(text):
    armies = {"Immune System": [], "Infection": []}
    current = None
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("Immune System:"):
            current = "Immune System"
            continue
        if line.startswith("Infection:"):
            current = "Infection"
            continue
        m = re.match(r"(\d+) units each with (\d+) hit points(?: \(([^)]*)\))?"
                     r" with an attack that does (\d+) (\w+) damage at initiative (\d+)", line)
        if not m:
            continue
        units, hp, modifiers, damage, damage_type, initiative = m.groups()
        weak = set()
        immune = set()
        if modifiers:
            for part in modifiers.split(";"):
                part = part.strip()
                if part.startswith("weak to "):
                    weak = {v.strip() for v in part[len("weak to "):].split(",")}
                elif part.startswith("immune to "):
                    immune = {v.strip() for v in part[len("immune to "):].split(",")}
        armies[current].append({
            "units": int(units), "hp": int(hp), "weak": weak, "immune": immune,
            "damage": int(damage), "type": damage_type, "initiative": int(initiative),
        })
    return armies


def effective_power(group):
    return group["units"] * group["damage"]


def damage_to(attacker, defender):
    if attacker["type"] in defender["immune"]:
        return 0
    power = effective_power(attacker)
    if attacker["type"] in defender["weak"]:
        return power * 2
    return power


def fight(armies, boost=0):
    armies = {name: [dict(g) for g in groups] for name, groups in armies.items()}
    for group in armies["Immune System"]:
        group["damage"] += boost
    while armies["Immune System"] and armies["Infection"]:
        order = []
        for name, groups in armies.items():
            for group in groups:
                order.append((name, group))
        chosen = {}
        taken = set()
        for name, group in sorted(order, key=lambda t: (-effective_power(t[1]), -t[1]["initiative"])):
            enemy_name = "Infection" if name == "Immune System" else "Immune System"
            options = [(damage_to(group, e), effective_power(e), e["initiative"], id(e), e)
                       for e in armies[enemy_name] if id(e) not in taken]
            options = [o for o in options if o[0] > 0]
            if options:
                options.sort(key=lambda o: (-o[0], -o[1], -o[2]))
                victim = options[0][4]
                chosen[id(group)] = victim
                taken.add(id(victim))
        killed = 0
        for name, group in sorted(order, key=lambda t: -t[1]["initiative"]):
            if group["units"] <= 0 or id(group) not in chosen:
                continue
            victim = chosen[id(group)]
            if victim["units"] <= 0:
                continue
            damage = damage_to(group, victim)
            units_lost = min(victim["units"], damage // victim["hp"])
            victim["units"] -= units_lost
            killed += units_lost
        for name in armies:
            armies[name] = [g for g in armies[name] if g["units"] > 0]
        if killed == 0:
            return None
    winner = "Immune System" if armies["Immune System"] else "Infection"
    return winner, sum(g["units"] for g in armies[winner])


def solve(text):
    armies = parse(text)
    result = fight(armies)
    part1 = result[1] if result else None
    boost = 1
    while True:
        result = fight(armies, boost)
        if result and result[0] == "Immune System":
            return part1, result[1]
        boost += 1


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
