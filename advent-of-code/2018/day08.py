"""Advent of Code 2018 Day 8: Memory Maneuver."""


def parse(numbers, index=0):
    children_count = numbers[index]
    meta_count = numbers[index + 1]
    index += 2
    children = []
    for _ in range(children_count):
        child, index = parse(numbers, index)
        children.append(child)
    metadata = numbers[index:index + meta_count]
    index += meta_count
    return (children, metadata), index


def total_metadata(node):
    children, metadata = node
    return sum(metadata) + sum(total_metadata(c) for c in children)


def value(node):
    children, metadata = node
    if not children:
        return sum(metadata)
    total = 0
    for m in metadata:
        if 1 <= m <= len(children):
            total += value(children[m - 1])
    return total


def solve(text):
    numbers = [int(v) for v in text.split()]
    root, _ = parse(numbers)
    return total_metadata(root), value(root)


def main():
    p1, p2 = solve(open("input.txt").read())
    print("Part 1:", p1)
    print("Part 2:", p2)


if __name__ == "__main__":
    main()
