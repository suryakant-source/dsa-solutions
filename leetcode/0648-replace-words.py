# 648. Replace Words
# Difficulty: Medium
# Topic: Trie
# Approach: Build a trie of the roots. For each word in the sentence walk the trie
#           and stop at the first node marked as a word end: that prefix is the
#           shortest root. Leave the word unchanged when the walk falls off the trie.
# Complexity: O(total root length + total sentence length) time, O(total root length) space.
# Solved: 2026-12-26
class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        root = {}
        for w in dictionary:
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node["$"] = True

        out = []
        for word in sentence.split():
            node = root
            prefix = []
            replaced = None
            for ch in word:
                if ch not in node:
                    break
                node = node[ch]
                prefix.append(ch)
                if "$" in node:
                    replaced = "".join(prefix)
                    break
            out.append(replaced if replaced is not None else word)
        return " ".join(out)
