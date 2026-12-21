# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

INF = float('inf')
NINF = float('-inf')

class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:
        self.mx = 0

        def helper(node):
            if node is None: return (0, NINF, INF, 1)

            lSum, lMin, lMax, lBST = helper(node.left)
            rSum, rMin, rMax, rBST = helper(node.right)

            if (node.left and node.val <= node.left.val) or (lMax != INF and node.val <= lMax): lBST = 0
            if (node.right and node.val >= node.right.val) or (rMin != NINF and node.val >= rMin): rBST = 0

            if lMin == NINF: lMin = node.val
            if rMax == INF: rMax = node.val

            if lBST and rBST:
                total = lSum + rSum + node.val
                self.mx = max(self.mx, total)
                return (total, lMin, rMax, 1)
            
            return (NINF, -1, -1, 0)
        
        helper(root)
        return self.mx
