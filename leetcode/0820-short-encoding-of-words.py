# 820. Short Encoding of Words
# Difficulty: Medium
# Topic: Trie
# Approach: Insert every word reversed into a trie. A word only needs its own copy in the
#           encoding when its end node has no children, meaning no longer word ends with it.
#           Each such leaf contributes its depth (word length) plus one for '#'.
# Complexity: O(total characters) time and space.
# Solved: 2026-12-29
class Solution:
    def minimumLengthEncoding(self, words: list[str]) -> int:
        root = {}
        for w in set(words):
            node = root
            for ch in reversed(w):
                node = node.setdefault(ch, {})
            node["$"] = True
        total = 0
        stack = [(root, 0)]
        while stack:
            node, depth = stack.pop()
            children = [v for k, v in node.items() if k != "$"]
            if not children:
                total += depth + 1
            else:
                for c in children:
                    stack.append((c, depth + 1))
        return total
