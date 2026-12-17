"""Advent of Code 2015 Day 21: RPG Simulator 20XX."""

import itertools

WEAPONS = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
ARMORS = [(0, 0, 0), (13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]
RINGS = [(25, 1, 0), (50, 2, 0), (100, 3, 0), (20, 0, 1), (40, 0, 2), (80, 0, 3)]


def parse(text):
    boss = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":")
        boss[k.strip().lower()] = int(v)
    return boss["hit points"], boss["damage"], boss["armor"]


def player_wins(player_hp, player_damage, player_armor, boss_hp, boss_damage, boss_armor):
    hp = player_hp
    bhp = boss_hp
    to_boss = max(1, player_damage - boss_armor)
    to_player = max(1, boss_damage - player_armor)
    while True:
        bhp -= to_boss
        if bhp <= 0:
            return True
        hp -= to_player
        if hp <= 0:
            return False


def loadouts():
    ring_choices = [()] + [(r,) for r in RINGS] + list(itertools.combinations(RINGS, 2))
    for weapon in WEAPONS:
        for armor in ARMORS:
            for rings in ring_choices:
                cost = weapon[0] + armor[0] + sum(r[0] for r in rings)
                damage = weapon[1] + armor[1] + sum(r[1] for r in rings)
                defence = weapon[2] + armor[2] + sum(r[2] for r in rings)
                yield cost, damage, defence


def solve(text, player_hp=100):
    boss_hp, boss_damage, boss_armor = parse(text)
    cheapest_win = None
    dearest_loss = None
    for cost, damage, defence in loadouts():
        if player_wins(player_hp, damage, defence, boss_hp, boss_damage, boss_armor):
            if cheapest_win is None or cost < cheapest_win:
                cheapest_win = cost
        else:
            if dearest_loss is None or cost > dearest_loss:
                dearest_loss = cost
    return cheapest_win, dearest_loss


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
