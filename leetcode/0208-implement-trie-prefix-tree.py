# 208. Implement Trie (Prefix Tree)
# Difficulty: Medium
# Topic: Trie
# Approach: Nested-dict trie; each node is a dict of children plus a "$" key marking a
#           complete word. search and startsWith walk the same path, search also checks
#           the end marker.
# Complexity: O(L) per operation, O(total characters) space.
# Solved: 2026-12-29
class Trie:

    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node:
                return False
            node = node[ch]
        return "$" in node

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            if ch not in node:
                return False
            node = node[ch]
        return True
