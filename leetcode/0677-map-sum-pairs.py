# 677. Map Sum Pairs
# Difficulty: Medium
# Topic: Trie
# Approach: Trie keyed by characters, the value stored at the word's end node. sum walks
#           to the prefix node and totals every value in that subtree.
# Complexity: insert O(L); sum O(L + size of the matching subtree).
# Solved: 2026-12-29
class MapSum:

    def __init__(self):
        self.root = {}

    def insert(self, key: str, val: int) -> None:
        node = self.root
        for ch in key:
            node = node.setdefault(ch, {})
        node["$"] = val

    def sum(self, prefix: str) -> int:
        node = self.root
        for ch in prefix:
            if ch not in node:
                return 0
            node = node[ch]
        total = 0
        stack = [node]
        while stack:
            cur = stack.pop()
            for k, v in cur.items():
                if k == "$":
                    total += v
                else:
                    stack.append(v)
        return total
