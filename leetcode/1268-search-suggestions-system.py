# 1268. Search Suggestions System
# Difficulty: Medium
# Topic: Trie (prefix search)
# Approach: Sort the products once, then for each prefix binary-search the sorted
#           list and take up to three consecutive entries that start with it.
# Complexity: O(P log P + L log P + 3L) time, O(1) extra space beyond the output.
# Solved: 2026-12-26
from bisect import bisect_left


class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        products = sorted(products)
        res = []
        for i in range(1, len(searchWord) + 1):
            pre = searchWord[:i]
            j = bisect_left(products, pre)
            bucket = []
            while j < len(products) and len(bucket) < 3 and products[j].startswith(pre):
                bucket.append(products[j])
                j += 1
            res.append(bucket)
        return res
