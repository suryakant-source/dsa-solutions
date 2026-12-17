"""Advent of Code 2015 Day 22: Wizard Simulator 20XX."""

import heapq

SPELLS = [
    ("Magic Missile", 53),
    ("Drain", 73),
    ("Shield", 113),
    ("Poison", 173),
    ("Recharge", 229),
]
INF = float("inf")


def parse(text):
    boss = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":")
        boss[k.strip().lower()] = int(v)
    return boss["hit points"], boss["damage"]


def tick(hp, mana, boss, shield, poison, recharge):
    """Apply active effects at the start of a turn, then age every timer."""
    if poison > 0:
        boss -= 3
    if recharge > 0:
        mana += 101
    shield_active = shield > 0
    return (hp, mana, boss, max(0, shield - 1), max(0, poison - 1),
            max(0, recharge - 1), shield_active)


def least_mana(boss_hp, boss_damage, player_hp, player_mana, hard):
    start = (player_hp, player_mana, boss_hp, 0, 0, 0)
    best = {start: 0}
    queue = [(0, start)]
    answer = INF
    while queue:
        spent, state = heapq.heappop(queue)
        if spent >= answer:
            break
        if best.get(state, INF) < spent:
            continue
        hp, mana, boss, shield, poison, recharge = state

        if hard:
            hp -= 1
        if hp <= 0:
            continue
        hp, mana, boss, shield, poison, recharge, _ = tick(hp, mana, boss, shield, poison, recharge)
        if boss <= 0:
            answer = min(answer, spent)
            continue

        for name, cost in SPELLS:
            if cost > mana:
                continue
            if name == "Shield" and shield > 0:
                continue
            if name == "Poison" and poison > 0:
                continue
            if name == "Recharge" and recharge > 0:
                continue
            nhp, nmana, nboss = hp, mana - cost, boss
            nshield, npoison, nrecharge = shield, poison, recharge
            if name == "Magic Missile":
                nboss -= 4
            elif name == "Drain":
                nboss -= 2
                nhp += 2
            elif name == "Shield":
                nshield = 6
            elif name == "Poison":
                npoison = 6
            else:
                nrecharge = 5
            nspent = spent + cost
            if nboss <= 0:
                answer = min(answer, nspent)
                continue

            nhp, nmana, nboss, nshield, npoison, nrecharge, shield_active = tick(
                nhp, nmana, nboss, nshield, npoison, nrecharge)
            if nboss <= 0:
                answer = min(answer, nspent)
                continue
            nhp -= max(1, boss_damage - (7 if shield_active else 0))
            if nhp <= 0:
                continue

            next_state = (nhp, nmana, nboss, nshield, npoison, nrecharge)
            if nspent < best.get(next_state, INF):
                best[next_state] = nspent
                heapq.heappush(queue, (nspent, next_state))
    return answer if answer != INF else None


def solve(text, player_hp=50, player_mana=500):
    boss_hp, boss_damage = parse(text)
    part1 = least_mana(boss_hp, boss_damage, player_hp, player_mana, False)
    part2 = least_mana(boss_hp, boss_damage, player_hp, player_mana, True)
    return part1, part2


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
