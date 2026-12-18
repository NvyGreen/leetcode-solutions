# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestValue(self, root: TreeNode | None, target: float) -> int:
        if root is None:
            return -1
        
        return self.helper(root, target)
    

    def helper(self, root: TreeNode | None, target: float) -> int | None:
        if root is None:
            return None
        
        if root.val == target:
            return root.val
        
        left = self.helper(root.left, target)
        right = self.helper(root.right, target)

        leftDiff = abs(left - target) if left is not None else float('inf')
        rightDiff = abs(right - target) if right is not None else float('inf')
        rootDiff = abs(root.val - target)
        winner = min(leftDiff, rightDiff, rootDiff)

        if winner == leftDiff:
            if winner == rightDiff and winner == rootDiff:
                return min(left, right, root.val)
            elif winner == rightDiff:
                return min(left, right)
            elif winner == rootDiff:
                return min(left, root.val)
            else:
                return left
        elif winner == rightDiff:
            if winner == rootDiff:
                return min(right, root.val)
            return right
        elif winner == rootDiff:
            return root.val
