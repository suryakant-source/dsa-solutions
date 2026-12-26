# 211. Design Add and Search Words Data Structure
# Difficulty: Medium
# Topic: Trie
# Approach: Nested-dict trie. addWord walks/creates nodes and marks the word end
#           with a "$" key. search walks characters; on "." it branches into every
#           child with DFS.
# Complexity: addWord O(L); search O(L) without wildcards, O(26^dots * L) worst case.
# Solved: 2026-12-26
class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def search(self, word: str) -> bool:
        def dfs(i, node):
            if i == len(word):
                return "$" in node
            ch = word[i]
            if ch == ".":
                for k, v in node.items():
                    if k != "$" and dfs(i + 1, v):
                        return True
                return False
            if ch not in node:
                return False
            return dfs(i + 1, node[ch])
        return dfs(0, self.root)
