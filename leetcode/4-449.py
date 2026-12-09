# LeetCode 449. Serialize and Deserialize BST
# https://leetcode.com/problems/serialize-and-deserialize-bst/
# Accepted as Suryakant_16 on 2026-12-09 16:30:15 IST (62/62 testcases)

class Codec:
    def serialize(self, root):
        vals = []
        def pre(node):
            if not node:
                return
            vals.append(str(node.val))
            pre(node.left)
            pre(node.right)
        pre(root)
        return ','.join(vals)

    def deserialize(self, data):
        vals = list(map(int, data.split(','))) if data else []
        idx = 0
        def build(lo, hi):
            nonlocal idx
            if idx >= len(vals) or not (lo < vals[idx] < hi):
                return None
            v = vals[idx]
            idx += 1
            node = TreeNode(v)
            node.left = build(lo, v)
            node.right = build(v, hi)
            return node
        return build(float('-inf'), float('inf'))
