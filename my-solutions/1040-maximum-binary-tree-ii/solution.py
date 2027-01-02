# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoMaxTree(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def helper(node):
            if not node: return TreeNode(val)
            elif node.val > val:
                node.right = helper(node.right)
                return node
            temp = TreeNode(val)
            temp.left = node
            return temp
        return helper(root)
